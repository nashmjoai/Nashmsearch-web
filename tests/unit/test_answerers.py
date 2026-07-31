# SPDX-License-Identifier: AGPL-3.0-or-later
# pylint: disable=missing-module-docstring,disable=missing-class-docstring,invalid-name

from parameterized import parameterized

import nashmsearch.plugins
import nashmsearch.answerers
import nashmsearch.preferences

from nashmsearch.extended_types import sxng_request

from tests import NashmSearchTestCase


class AnswererTest(NashmSearchTestCase):

    def setUp(self):
        super().setUp()

        self.storage = nashmsearch.plugins.PluginStorage()
        engines = {}
        self.pref = nashmsearch.preferences.Preferences(["simple"], ["general"], engines, self.storage)
        self.pref.parse_dict({"locale": "en"})

    @parameterized.expand(nashmsearch.answerers.STORAGE.answerer_list)
    def test_unicode_input(self, answerer_obj: nashmsearch.answerers.Answerer):

        with self.app.test_request_context():
            sxng_request.preferences = self.pref

            unicode_payload = "árvíztűrő tükörfúrógép"
            for keyword in answerer_obj.keywords:
                query = f"{keyword} {unicode_payload}"
                self.assertIsInstance(answerer_obj.answer(query), list)
