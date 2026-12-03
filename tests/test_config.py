"""Tests for database configuration."""

import os
import runpy
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch


CONFIG_PATH = Path(__file__).resolve().parents[1] / "service" / "config.py"


class TestConfiguration(TestCase):
    """Tests for database connection settings."""

    def test_default_database_configuration(self):
        """It should build the default database URI."""
        with patch.dict(os.environ, {}, clear=True):
            config = runpy.run_path(str(CONFIG_PATH))
        self.assertEqual(
            config["SQLALCHEMY_DATABASE_URI"],
            "postgresql://postgres:postgres@localhost:5432/postgres",
        )

    def test_explicit_database_uri(self):
        """It should honor an explicit database URI."""
        uri = "postgresql://test:test@localhost:5432/testdb"
        with patch.dict(os.environ, {"DATABASE_URI": uri}, clear=True):
            config = runpy.run_path(str(CONFIG_PATH))
        self.assertEqual(config["SQLALCHEMY_DATABASE_URI"], uri)
