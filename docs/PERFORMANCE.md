# Cold start : catalog-api 

Targe: startup <=2.0s

| Revision |Change | startup_ms |  /search cound of "steel kettle" | 
|---|---|---|---|
| V1 |- | 8588 |172|
| cand-a | startup cpu boost enabled | 7808| 172|
| cand-b |index build at image build time(tools/build_index), no pandas imported during runtime stage | 1807 |172|

desicion : cand-b as it brought down startup time to <2s