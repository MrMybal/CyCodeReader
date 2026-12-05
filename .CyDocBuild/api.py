"""Prepare bilingual public contracts for CyDoc's official neutral API importer."""
import hashlib
import json
import re
from pathlib import Path

WORK = Path(__file__).resolve().parent
GROUPS = {'documents': ('Documents', 'Documents'), 'search': ('Live search', 'Recherche dans les documents'), 'text': ('Text transforms', 'Transformations de texte'), 'plugins': ('Extensions', 'Extensions'), 'automation': ('Automation', 'Automatisation'), 'jobs': ('Durable jobs', 'Tâches durables'), 'resources': ('Resources', 'Ressources'), 'ui': ('Interface', 'Interface'), 'editor': ('Editor', 'Éditeur')}

FIELD = {
    'path': ('User file path permitted by the connection identity.', 'Chemin du fichier utilisateur autorisé par l’identité de connexion.'),
    'expectedRevision': ('Current revision returned by a preceding read; a stale revision rejects the change.', 'Révision courante retournée par une lecture préalable ; une révision périmée fait rejeter la modification.'),
    'revision': ('Revision issued by the native service; preserve its exact value.', 'Révision émise par le service natif ; conservez sa valeur exacte.'),
    'previewId': ('Identifier issued by the matching preview operation.', 'Identifiant émis par l’opération de prévisualisation correspondante.'),
    'id': ('Service-issued identifier for the selected object.', 'Identifiant émis par le service pour l’objet sélectionné.'),
    'content': ('UTF-8 document content.', 'Contenu du document en UTF-8.'),
    'text': ('Text supplied to this operation.', 'Texte fourni à cette opération.'),
    'offset': ('Start offset within the bounded result.', 'Position de départ dans le résultat borné.'),
    'limit': ('Maximum number of items or characters requested.', 'Nombre maximal d’éléments ou de caractères demandé.'),
    'line': ('Line position in the coordinate system exposed by this service.', 'Numéro de ligne dans le système de coordonnées exposé par ce service.'),
    'column': ('Column position in the coordinate system exposed by this service.', 'Numéro de colonne dans le système de coordonnées exposé par ce service.'),
    'repository': ('Selected repository identity or path.', 'Identité ou chemin du dépôt sélectionné.'),
    'timeoutSeconds': ('Process deadline in seconds.', 'Délai maximal du processus en secondes.'),
    'engineRoot': ('Root of the Unreal Engine installation to use.', 'Racine de l’installation Unreal Engine à utiliser.'),
    'target': ('Target selected from the discovered project or service results.', 'Cible sélectionnée parmi les résultats du projet ou du service.'),
    'configuration': ('Configuration supported by the selected project.', 'Configuration prise en charge par le projet sélectionné.'),
    'platform': ('Platform supported by the selected toolchain.', 'Plateforme prise en charge par la chaîne d’outils choisie.'),
    'cursor': ('Continuation cursor returned by the preceding response.', 'Curseur de continuation retourné par la réponse précédente.')
}


def technical(schema):
    if isinstance(schema, list): return [technical(item) for item in schema]
    if isinstance(schema, dict):
        return {key: technical(value) for key, value in schema.items()
                if not (key in {'description', 'title', '$comment'} and isinstance(value, str))}
    return schema


def generate():
    descriptor = json.loads((WORK.parent / 'app/CyTool.json').read_text('utf-8'))
    operations = descriptor['operations']
    translated = json.loads((WORK / 'api-fr.json').read_text('utf-8'))
    assert set(translated) == {op['id'] for op in operations}, 'Review all operation translations'
    cache = WORK / '.cache'; cache.mkdir(exist_ok=True)
    for locale in ('en', 'fr'):
        fr = locale == 'fr'
        t = lambda en, french: french if fr else en
        symbols = []
        for op in operations:
            identity = op['id']; group = identity.split('_')[0]
            summary = translated[identity] if fr else re.split(r'(?<=\.)\s', op['description'], maxsplit=1)[0]
            # Descriptions are concise prose; the complete executable constraints
            # remain in the two public JSON Schemas below, never in source listings.
            summary = re.sub(r'\s+', ' ', summary).strip().replace(': ', ' — ')
            inputs, outputs = technical(op['inputSchema']), technical(op['outputSchema'])
            parameters = []
            for key, schema in inputs.get('properties', {}).items():
                constraint = {k: v for k, v in schema.items() if k not in {'type', 'properties', 'items'}}
                prose = FIELD.get(key, ('Value accepted by the input schema below.', 'Valeur acceptée par le schéma d’entrée ci-dessous.'))[int(fr)]
                if constraint: prose += ' ' + t('Constraints: ', 'Contraintes : ') + '`' + json.dumps(constraint, ensure_ascii=False, separators=(',', ':')) + '`'
                parameters.append({'name': key, 'type': str(schema.get('type', 'JSON')), 'optional': key not in inputs.get('required', []), 'default': schema.get('default', ''), 'description': prose})
            stem = identity.rsplit('_', 1)[0]
            relations = [{'key': other['id'], 'name': other['id']} for other in operations if other['id'] != identity and other['id'].rsplit('_', 1)[0] == stem][:8]
            signature = identity + '({' + ', '.join(p['name'] + ('?' if p['optional'] else '') + ': ' + p['type'] for p in parameters) + '}) -> JSON'
            contract = t('Use the official MCP tool `' + identity + '` through a connected CyMCPSDK client. This is an operation contract, not a C++ function. Read the [shared request and transaction rules](doc:api-links#contract) before making changes.', 'Utilisez l’outil MCP officiel `' + identity + '` depuis un client CyMCPSDK connecté. Il s’agit d’un contrat d’opération, pas d’une fonction C++. Consultez les [règles communes des requêtes et transactions](doc:api-links#contract) avant toute modification.')
            # Large schemas remain complete and readable, but do not need tens
            # of thousands of Prism spans in every locale's startup payload.
            def block(schema):
                text = json.dumps(schema, ensure_ascii=False, indent=2)
                return '\n\n```' + ('json' if len(text) < 2500 else 'text') + '\n' + text + '\n```\n'
            schemas = '\n## ' + t('Input schema', 'Schéma d’entrée') + ' {#input-schema}' + block(inputs) + '\n## ' + t('Result schema', 'Schéma du résultat') + ' {#result-schema}' + block(outputs)
            symbols.append({'name': identity, 'key': identity, 'group': group, 'kind': 'operation', 'language': 'text', 'summary': summary, 'description': summary + '\n\n' + t('MCP / Code Mode name: ', 'Nom MCP / Code Mode : ') + '`' + op.get('sdkName', identity) + '`. ' + t('Legacy CLI/API alias: ', 'Alias CLI/API historique : ') + '`' + identity + '`.\n\n' + contract, 'signature': signature, 'parameters': parameters, 'returnType': 'JSON', 'returns': t('Validated result returned directly. Use jobs_list/jobs_get to reconcile durable receipts after interrupted responses. A buffer mutation does not imply an explicit save.', 'Résultat validé retourné directement. Utilisez jobs_list/jobs_get pour consulter les reçus durables après une réponse interrompue. Une modification du tampon ne vaut pas enregistrement explicite.'), 'references': relations, 'schemas': schemas, 'revision': hashlib.sha256(json.dumps(op, sort_keys=True).encode()).hexdigest()[:12]})
        (cache / ('api-' + locale + '.json')).write_text(json.dumps({'symbols': symbols}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        for index, (group, names) in enumerate(GROUPS.items()):
            selected = [symbol for symbol in symbols if symbol['group'] == group]
            title = names[int(fr)]
            description = t('Public operations for ', 'Opérations publiques pour ') + title + '.'
            body = description + '\n\n' + t('These contracts describe the native service exposed by the official SDK/MCP integration. Availability depends on the configured backend, project and permissions. Consult the [common contract](doc:api-links#contract) for revisions, previews and asynchronous jobs.', 'Ces contrats décrivent le service natif exposé par l’intégration SDK/MCP officielle. La disponibilité dépend du service configuré, du projet et des autorisations. Consultez le [contrat commun](doc:api-links#contract) pour les révisions, les aperçus et les tâches asynchrones.')
            body += '\n\n## ' + t('Operations', 'Opérations') + ' {#operations}\n\n'
            body += '\n'.join('- [`' + s['name'] + '`](doc:operation-' + s['name'].replace('_', '-') + '-' + s['name'].replace('_', '-') + ') — ' + s['summary'] for s in selected)
            front = f'id: api-{group}\ntitle: {title}\ndescription: {description}\nsection: ' + t('API reference', 'Référence API') + f'\nparent: api-links\nprevious: api-links#contract\nnext:\nkind: api\norder: {510 + index}\n' + ('sourceRevision' if fr else 'revision') + ': 2'
            (WORK / 'manual' / locale / ('api-' + group + '.md')).write_text('---\n' + front + '\n---\n\n' + body + '\n', encoding='utf-8')


if __name__ == '__main__': generate()
