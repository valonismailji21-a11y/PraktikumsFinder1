#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CloudPWATests(unittest.TestCase):
    def test_required_files_exist(self):
        for rel in [
            'index.html','app.js','styles.css','manifest.webmanifest','service-worker.js','app-data.js',
            'data/jobs.json','data/metadata.json','data/seed_jobs.json','scripts/update_jobs.py',
            '.github/workflows/update-jobs.yml','ANLEITUNG_IPHONE_OHNE_PC_SERVER.md'
        ]:
            self.assertTrue((ROOT / rel).exists(), rel)

    def test_jobs_json_valid(self):
        jobs = json.loads((ROOT / 'data/jobs.json').read_text(encoding='utf-8'))
        self.assertGreaterEqual(len(jobs), 10)
        required = {'id','title','company','location','canton','suitability','source_url','desirability_score','map_lat','map_lng'}
        for job in jobs:
            self.assertTrue(required.issubset(job.keys()), job)
            self.assertTrue(str(job['source_url']).startswith('https://'), job['source_url'])
            self.assertGreaterEqual(int(job['desirability_score']), 0)
            self.assertLessEqual(int(job['desirability_score']), 100)

    def test_metadata_cloud_mode(self):
        meta = json.loads((ROOT / 'data/metadata.json').read_text(encoding='utf-8'))
        self.assertEqual(meta.get('mode'), 'cloud_static_pwa')
        self.assertFalse(meta.get('requires_local_pc'))

    def test_manifest_valid(self):
        manifest = json.loads((ROOT / 'manifest.webmanifest').read_text(encoding='utf-8'))
        self.assertEqual(manifest['display'], 'standalone')
        self.assertEqual(manifest['start_url'], './index.html')
        self.assertGreaterEqual(len(manifest.get('icons', [])), 4)

    def test_index_has_pwa_and_mobile_tags(self):
        html = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('apple-mobile-web-app-capable', html)
        self.assertIn('viewport', html)
        self.assertIn('Content-Security-Policy', html)
        self.assertIn('id="mapSvg"', html)
        self.assertIn('Zum Home-Bildschirm', html)

    def test_map_is_internal_no_leaflet_dependency(self):
        all_text = '\n'.join(p.read_text(encoding='utf-8', errors='ignore') for p in [ROOT/'index.html', ROOT/'app.js', ROOT/'styles.css'])
        self.assertNotIn('leaflet', all_text.lower())
        self.assertNotIn('mapbox', all_text.lower())
        self.assertIn('rendermap', all_text.lower())
        self.assertIn('mapmarkers', all_text.lower())

    def test_no_local_pc_dependency_in_runtime(self):
        runtime = '\n'.join((ROOT / rel).read_text(encoding='utf-8', errors='ignore') for rel in ['index.html','app.js','styles.css','service-worker.js','manifest.webmanifest'])
        forbidden = ['127.0.0.1', 'localhost', 'tailscale', 'trycloudflare', ':8787']
        for token in forbidden:
            self.assertNotIn(token, runtime.lower())

    def test_no_incomplete_markers(self):
        for path in ROOT.rglob('*'):
            if path.is_file() and path.suffix in {'.html','.js','.css','.py','.md','.yml','.json','.webmanifest'}:
                text = path.read_text(encoding='utf-8', errors='ignore').lower()
                if path.name != 'run_tests.py':
                    self.assertNotIn('todo', text, str(path))
                if path.name != 'run_tests.py':
                    self.assertNotIn('placeholder-logik', text, str(path))

    def test_github_action_scheduled(self):
        workflow = (ROOT / '.github/workflows/update-jobs.yml').read_text(encoding='utf-8')
        self.assertIn("*/30 * * * *", workflow)
        self.assertIn('contents: write', workflow)
        self.assertIn('scripts/update_jobs.py', workflow)

    def test_app_data_matches_jobs(self):
        jobs = json.loads((ROOT / 'data/jobs.json').read_text(encoding='utf-8'))
        app_data = (ROOT / 'app-data.js').read_text(encoding='utf-8')
        self.assertTrue(app_data.startswith('window.PF_BOOTSTRAP_DATA = '))
        self.assertIn(jobs[0]['id'], app_data)

if __name__ == '__main__':
    unittest.main(verbosity=2)
