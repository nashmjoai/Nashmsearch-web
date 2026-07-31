# SPDX-License-Identifier: AGPL-3.0-or-later
# pylint: disable=missing-module-docstring,disable=missing-class-docstring,invalid-name

import pathlib
import os
import aiounittest


os.environ.pop('SEARXNG_SETTINGS_PATH', None)
os.environ['SEARXNG_DISABLE_ETC_SETTINGS'] = '1'


class NashmSearchTestLayer:
    """Base layer for non-robot tests."""

    __name__ = 'NashmSearchTestLayer'

    @classmethod
    def setUp(cls):
        pass

    @classmethod
    def tearDown(cls):
        pass

    @classmethod
    def testSetUp(cls):
        pass

    @classmethod
    def testTearDown(cls):
        pass


class NashmSearchTestCase(aiounittest.AsyncTestCase):
    """Base test case for non-robot tests."""

    layer = NashmSearchTestLayer

    SETTINGS_FOLDER = pathlib.Path(__file__).parent / "unit" / "settings"
    TEST_SETTINGS = "test_settings.yml"

    def setUp(self):
        self.init_test_settings()

    def setattr4test(self, obj, attr, value):
        """setattr(obj, attr, value) but reset to the previous value in the
        cleanup."""
        previous_value = getattr(obj, attr)

        def cleanup_patch():
            setattr(obj, attr, previous_value)

        self.addCleanup(cleanup_patch)
        setattr(obj, attr, value)

    def init_test_settings(self):
        """Sets ``SEARXNG_SETTINGS_PATH`` environment variable an initialize
        global ``settings`` variable and the ``logger`` from a test config in
        :origin:`tests/unit/settings/`.
        """

        os.environ['SEARXNG_SETTINGS_PATH'] = str(self.SETTINGS_FOLDER / self.TEST_SETTINGS)

        # pylint: disable=import-outside-toplevel
        import nashmsearch
        import nashmsearch.locales
        import nashmsearch.plugins
        import nashmsearch.search
        import nashmsearch.webapp

        # https://flask.palletsprojects.com/en/stable/config/#builtin-configuration-values
        # nashmsearch.webapp.app.config["DEBUG"] = True
        nashmsearch.webapp.app.config["TESTING"] = True  # to get better error messages
        nashmsearch.webapp.app.config["EXPLAIN_TEMPLATE_LOADING"] = True

        nashmsearch.init_settings()
        nashmsearch.plugins.initialize(nashmsearch.webapp.app)

        # nashmsearch.search.initialize will:
        # - load the engines and
        # - initialize nashmsearch.network, nashmsearch.metrics, nashmsearch.processors and nashmsearch.search.checker

        nashmsearch.search.initialize(
            check_network=True,
            enable_metrics=nashmsearch.get_setting("general.enable_metrics"),  # type: ignore
        )

        # pylint: disable=attribute-defined-outside-init
        self.app = nashmsearch.webapp.app
        self.client = self.app.test_client()
