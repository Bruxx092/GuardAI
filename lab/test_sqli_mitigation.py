"""
Testes automatizados do laboratório AppSec (SQL Injection — CWE-89).

Valida dois comportamentos:
1. A versão didática vulnerável (`app_vulnerable.py`) sofre bypass de autenticação
   com payloads clássicos de SQL Injection.
2. A versão corrigida (`app.py`) bloqueia os mesmos payloads enquanto mantém o
   login legítimo funcionando normalmente.
"""

import sqlite3
import unittest

from app import init_db as init_secure_db
from app import login_secure
from app_vulnerable import init_db as init_vulnerable_db
from app_vulnerable import login_vulnerable


class TestSqlInjectionMitigation(unittest.TestCase):
    def setUp(self) -> None:
        self.vuln_conn = sqlite3.connect(":memory:")
        init_vulnerable_db(self.vuln_conn)

        self.secure_conn = sqlite3.connect(":memory:")
        init_secure_db(self.secure_conn)

    def tearDown(self) -> None:
        self.vuln_conn.close()
        self.secure_conn.close()

    def test_valid_credentials_work_in_both_versions(self) -> None:
        vuln_user = login_vulnerable(self.vuln_conn, "estudante", "dio-guardai-2026")
        secure_user = login_secure(self.secure_conn, "estudante", "dio-guardai-2026")

        self.assertIsNotNone(vuln_user)
        self.assertEqual(vuln_user["username"], "estudante")
        self.assertIsNotNone(secure_user)
        self.assertEqual(secure_user["username"], "estudante")

    def test_invalid_password_rejected_in_secure_version(self) -> None:
        self.assertIsNone(login_secure(self.secure_conn, "admin", "senha-errada"))

    def test_vulnerable_version_allows_sqli_bypass(self) -> None:
        # Confirma que o código didático vulnerável realmente apresenta a falha CWE-89
        bypass = login_vulnerable(self.vuln_conn, "admin' --", "qualquer-coisa")
        self.assertIsNotNone(bypass)
        self.assertEqual(bypass["username"], "admin")

    def test_secure_version_blocks_sqli_payloads(self) -> None:
        sqli_payloads = [
            ("admin' --", "qualquer-coisa"),
            ("' OR '1'='1' --", "qualquer-coisa"),
            ("admin", "' OR '1'='1"),
            ("' UNION SELECT 1, 'admin', 'admin' --", "x"),
        ]
        for username, password in sqli_payloads:
            with self.subTest(username=username, password=password):
                self.assertIsNone(login_secure(self.secure_conn, username, password))


if __name__ == "__main__":
    unittest.main()
