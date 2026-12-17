"""Static deployment wiring: Korean follows the existing language pipeline."""
import json
from pathlib import Path
import re
import sys
import unittest

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import anchors

ROOT = Path(__file__).resolve().parents[2]


class DeployWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.workflow = yaml.load(
            (ROOT / '.github/workflows/deploy.yml').read_text(encoding='utf-8'),
            Loader=yaml.BaseLoader,
        )

    def test_language_matrix_matches_registered_sites(self):
        step = next(step for step in self.workflow['jobs']['prepare']['steps']
                    if step.get('id') == 'langs')
        match = re.search(r"echo 'json=(\[[^\n]+\])' >> \"\$GITHUB_OUTPUT\"", step['run'])
        self.assertIsNotNone(match)
        languages = json.loads(match[1])
        self.assertEqual(len(languages), len(set(languages)))
        self.assertEqual(set(anchors.LANGS), set(languages))
        self.assertIn('ko', languages)
        for language in languages:
            self.assertTrue((ROOT / 'docs' / language / 'mkdocs.yml').is_file(), language)
        prepare = self.workflow['jobs']['prepare']
        self.assertEqual('${{ steps.langs.outputs.json }}', prepare['outputs']['langs_json'])

    def test_build_strict_artifact_and_publish_share_language_list(self):
        jobs = self.workflow['jobs']
        matrix = '${{ fromJSON(needs.prepare.outputs.langs_json) }}'
        for name in ('build', 'strict'):
            self.assertEqual('prepare', jobs[name]['needs'])
            self.assertEqual(matrix, jobs[name]['strategy']['matrix']['lang'])
            self.assertEqual('false', jobs[name]['strategy']['fail-fast'])
        build = next(step for step in jobs['build']['steps']
                     if step.get('name') == 'Build ${{ matrix.lang }} MkDocs site')
        self.assertEqual('docs/${{ matrix.lang }}', build['working-directory'])
        self.assertEqual('mkdocs build --site-dir ../../site/${{ matrix.lang }}', build['run'])
        upload = next(step for step in jobs['build']['steps']
                      if step.get('uses', '').startswith('actions/upload-artifact@'))
        self.assertEqual('site-${{ matrix.lang }}', upload['with']['name'])
        self.assertEqual('site/${{ matrix.lang }}', upload['with']['path'])
        strict = next(step for step in jobs['strict']['steps']
                      if step.get('name') == 'Strict build ${{ matrix.lang }}')
        self.assertIn('mkdocs build --strict', strict['run'])
        self.assertEqual('docs/${{ matrix.lang }}', strict['working-directory'])
        deploy = jobs['deploy']
        self.assertEqual(['prepare', 'build'], deploy['needs'])
        download = next(step for step in deploy['steps']
                        if step.get('uses', '').startswith('actions/download-artifact@'))
        self.assertEqual({'pattern': 'site-*', 'path': 'site'}, download['with'])
        copy = next(step['run'] for step in deploy['steps']
                    if step.get('name') == 'Deploy built docs to docs-build')
        self.assertIn("for lang in ${{ join(fromJSON(needs.prepare.outputs.langs_json), ' ') }}; do", copy)
        self.assertIn('cp -r site/site-$lang/. docs-build/kvm/$lang/', copy)
        target = next(step for step in deploy['steps']
                      if step.get('name') == 'Checkout target repo (docs-build)')
        self.assertEqual('gl-inet/docs-build', target['with']['repository'])
        self.assertEqual('${{ secrets.DEPLOY_KEY }}', target['with']['ssh-key'])

    def test_existing_push_and_manual_triggers_are_preserved(self):
        self.assertEqual(['master'], self.workflow['on']['push']['branches'])
        self.assertIn('workflow_dispatch', self.workflow['on'])
        self.assertNotIn('pull_request', self.workflow['on'])
        self.assertEqual('false', self.workflow['concurrency']['cancel-in-progress'])


if __name__ == '__main__':
    unittest.main()
