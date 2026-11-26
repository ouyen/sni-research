# SNI Research

基于真实 TCP/TLS/HTTP 对照实验的精确主机名 SNI 调整能力研究，包含完整结果、证据及复现脚本。

## 2026-11-26 数据集

研究 **331 个主机**，其中 **319 个**获得目标地址并进行连接测试，保留 **5,107 条**探测记录。

- [完整报告与复现方法](datasets/2026-11-26/README.md)
- [全部331项结果](datasets/2026-11-26/all_results.md) · [CSV](datasets/2026-11-26/all_results.csv)
- [完整JSON、原始结果及证书ZIP](datasets/2026-11-26/all_results.zip)
- [91个无需证书例外的直接省略候选](datasets/2026-11-26/capability_omit_sni_hosts.json)
- [50个需要证书例外的候选](datasets/2026-11-26/capability_certificate_exception_candidates.json)
- [IP条件](datasets/2026-11-26/capability_conditional_hosts.json) · [替代SNI证据](datasets/2026-11-26/capability_replace_sni_map.json)

成功判据：同IP、同原始HTTP Host、相同请求，至少三轮收到任意有效HTTP响应（包括301、403、404）。原始SNI正常也验证省略/替换能力。94个主机另外满足原始SNI握手失败、调整后HTTP可达的对照。

这些结果说明本次测试出口的兼容能力或SNI敏感差异，不直接证明网络封锁归因，不保证其他网络也可通过。DNS污染未做运营商DNS对照。未测试QUIC、完整站点功能或Chromium特有验证策略。证书例外名单不是自动放行所有SSL错误的授权。

## 公开版本与隐私

已隐去测试者出口IP、本地接口与路由、代理地址、本机路径等信息；目标服务IP、SNI值、证书及HTTP结果保留。ZIP内的日志与JSON也已处理。详见[公开版本说明](PRIVACY.md)。公开文件有独立SHA-256，不冒充未修改的原始日志。

来源快照在数据集sources目录，保留项目URL、commit和采集时间；第三方材料归各自权利人，原有授权继续适用。
