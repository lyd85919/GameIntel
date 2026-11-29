# GameIntel

游戏情报资源中心。研究微信/抖音小游戏、休闲手游和 Steam 独立/中小体量游戏；积累可追溯的历史市场数据，服务品类研究和自媒体图表。

当前阶段：G0.1 数据底座。详见 [G0 合同](docs/G0.md)。

```sh
python -m gameintel init
python -m unittest discover -s tests -v
```

Python 3.11+，仅标准库。无 AI/API 密钥依赖。默认不联网，不自动发布数据。
