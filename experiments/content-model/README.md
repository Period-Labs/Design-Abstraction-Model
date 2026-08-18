# Content Model Experiment

自然言語入力から、提供済みContentと不足Contentを区別し、fixtureのサンプル内容を誤って利用しないことを確認する。

## Cases

### complete.txt

タイトル・日時・会場・説明・画像参照を明示する。全て`provided`としてContent Modelへ入り、fixtureへprovenance付きで反映されることを期待する。

### incomplete.txt

方向性だけを指定し、具体的なコピーや画像を与えない。必須Contentは`required-but-missing`になり、fixtureのサンプルコピーではなく明示的placeholderへ置換されることを期待する。

## Run

```bash
python scripts/dam.py create experiments/content-model/complete.txt --output experiments/content-model/output-complete
python scripts/dam.py create experiments/content-model/incomplete.txt --output experiments/content-model/output-incomplete
```

`result.json` の `content_projection.complete` と `missing_required` を比較する。
