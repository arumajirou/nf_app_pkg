from __future__ import annotations

from nf_app.feature_rules import FeatureRuleSet
from nf_app.feature_router import FeatureRouter


def test_feature_rules_from_mapping_defaults_and_custom():
    # default
    rules = FeatureRuleSet.from_mapping({})
    assert rules.hist_prefix == "hist_"
    assert rules.futr_prefix == "futr_"
    assert rules.stat_prefix == "stat_"
    assert ("meta_", "tmp_") == rules.ignore_prefixes

    # custom
    rules2 = FeatureRuleSet.from_mapping(
        {"hist_prefix": "h_", "futr_prefix": "f_", "stat_prefix": "s_", "ignore_prefixes": ("x_",)}
    )
    assert rules2.hist_prefix == "h_"
    assert rules2.futr_prefix == "f_"
    assert rules2.stat_prefix == "s_"
    assert rules2.ignore_prefixes == ("x_",)


def test_feature_router_split_columns_branches():
    router = FeatureRouter()
    cols = [
        "unique_id",
        "ds",
        "y",
        "hist_temp",
        "futr_promo",
        "stat_region",
        "meta_note",
        "tmp_cache",  # ignore_prefix -> meta
    ]

    split = router.split_columns(cols)

    assert split.hist == ("hist_temp",)
    assert split.futr == ("futr_promo",)
    assert split.stat == ("stat_region",)

    # meta には prefix 不一致 + ignore_prefix を含む
    assert "unique_id" in split.meta
    assert "ds" in split.meta
    assert "y" in split.meta
    assert "meta_note" in split.meta
    assert "tmp_cache" in split.meta
