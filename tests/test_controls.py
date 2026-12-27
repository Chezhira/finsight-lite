from finsight import validate


def test_invalid_leg_cannot_balance(monkeypatch, tmp_path):
    original = validate._read_csv

    def read(name, folder):
        data = original(name, folder)
        if name == "gl_transactions":
            data["debit"] = data.debit.astype(object)
            data.loc[0, "debit"] = "invalid"
        return data
    monkeypatch.setattr(validate, "_read_csv", read)
    errors = validate.validate_sample_data(output_dir=tmp_path).exceptions
    assert ((errors.rule_name == "gl_invalid_amount") & (errors.severity == "Critical")).any()
