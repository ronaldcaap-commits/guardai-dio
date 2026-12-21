from app import laboratorio, setor
from pathlib import Path
import unittest

class Verificacao(unittest.TestCase):
    def setUp(self):
        self.db = laboratorio()
        self.addCleanup(self.db.close)

    def test_apostrofo(self):
        self.assertEqual(setor(self.db, "O'Neil"), 'TI')

    def test_ausente(self):
        self.assertIsNone(setor(self.db, 'Sem cadastro'))

    def test_unicode(self):
        self.assertEqual(setor(self.db, 'D’Ávila'), 'Redes')

    def test_parametro(self):
        from unittest.mock import Mock
        db = Mock()
        db.execute.return_value.fetchone.return_value = None
        setor(db, 'Ana')
        db.execute.assert_called_once_with('SELECT setor FROM perfis WHERE nome = ?', ('Ana',))

    def test_estrutura(self):
        pasta = Path('skills/vulnerability-analysis')
        for arquivo in [pasta/'SKILL.md', pasta/'README.md', Path('agent/persona.md'),
                        Path('agent/knowledge/security-basics.md'), Path('AGENTS.md')]:
            self.assertTrue(arquivo.read_text(encoding='utf8').strip())
        self.assertIn('vulnerability-analysis', Path('AGENTS.md').read_text(encoding='utf8'))
