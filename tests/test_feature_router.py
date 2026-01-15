from nf_app.feature_rules import FeatureRuleSet
from nf_app.feature_router import FeatureRouter


def test_feature_router_splits_columns(sample_raw_df):
    router = FeatureRouter(FeatureRuleSet(hist_prefix="hist_", futr_prefix="futr_", stat_prefix="stat_"))
    split = router.split_columns(sample_raw_df.columns)

    assert "hist_x1" in split.hist
    assert "futr_x1" in split.futr
    assert "stat_s1" in split.stat
    assert "unique_id" in split.meta
