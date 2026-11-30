from django.test import TestCase


class TemplateTagsTest(TestCase):
    def test_current_filters_html(self):
        from django_stachoutils.templatetags.stachoutils_extras import current_filters

        filters = [
            (
                'statut',
                [
                    ('valide__exact=1&assistant__exact=6', 'All', True),
                    ('valide__exact=1&assistant__exact=6&statut__exact=1', 'Relation Client', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=2', 'Production', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=3', 'P.A.O.', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=4', 'Publicité à Valider', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=5', 'Accord Bon à Tirer', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=6', 'Publicité Modifiée', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=7', 'OK Fab', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=8', 'Correction Demandées', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=9', 'BAT Bloqué', False),
                ],
            ),
            (
                'BAT demandé',
                [
                    ('valide__exact=1&assistant__exact=6', 'All', None),
                    ('valide__exact=1&assistant__exact=6&bat_demande__exact=1', 'Oui', False),
                    ('valide__exact=1&assistant__exact=6&bat_demande__exact=0', 'Non', True),
                ],
            ),
            (
                'chargé de clientèle',
                [
                    ('valide__exact=1', 'All', None),
                    ('valide__exact=1&assistant__exact=8', 'Isabelle G.', False),
                    ('valide__exact=1&assistant__exact=6', 'Marie-Françoise B.', True),
                    ('valide__exact=1&assistant__exact=41', 'Émilie G.', False),
                    ('valide__exact=1&assistant__exact=1445', 'Séverine T.', False),
                    ('assistant__isnull=True&valide__exact=1&assistant__exact=6', 'Aucun', None),
                ],
            ),
        ]

        self.assertEqual(
            current_filters(filters),
            ['BAT demandé: <strong>Non</strong>', 'chargé de clientèle: <strong>Marie-Françoise B.</strong>'],
        )

        # Should works with a filter not selected.
        filters = [
            (
                'statut',
                [
                    ('valide__exact=1&assistant__exact=6', 'All', None),
                    ('valide__exact=1&assistant__exact=6&statut__exact=1', 'Relation Client', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=2', 'Production', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=3', 'P.A.O.', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=4', 'Publicité à Valider', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=5', 'Accord Bon à Tirer', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=6', 'Publicité Modifiée', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=7', 'OK Fab', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=8', 'Correction Demandées', False),
                    ('valide__exact=1&assistant__exact=6&statut__exact=9', 'BAT Bloqué', False),
                ],
            ),
            (
                'BAT demandé',
                [
                    ('valide__exact=1&assistant__exact=6', 'All', None),
                    ('valide__exact=1&assistant__exact=6&bat_demande__exact=1', 'Oui', False),
                    ('valide__exact=1&assistant__exact=6&bat_demande__exact=0', 'Non', True),
                ],
            ),
            (
                'chargé de clientèle',
                [
                    ('valide__exact=1', 'All', None),
                    ('valide__exact=1&assistant__exact=8', 'Isabelle G.', False),
                    ('valide__exact=1&assistant__exact=6', 'Marie-Françoise B.', True),
                    ('valide__exact=1&assistant__exact=41', 'Émilie G.', False),
                    ('valide__exact=1&assistant__exact=1445', 'Séverine T.', False),
                    ('assistant__isnull=True&valide__exact=1&assistant__exact=6', 'Aucun', None),
                ],
            ),
        ]

        self.assertEqual(
            current_filters(filters),
            ['BAT demandé: <strong>Non</strong>', 'chargé de clientèle: <strong>Marie-Françoise B.</strong>'],
        )
