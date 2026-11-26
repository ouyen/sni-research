# SNI 调整研究：331 个主机完整结果

测试日期：2026-11-26，Asia/Shanghai。本机直连出口测试，Cloudflare DoH 在省略 SNI 的连接上独立验证证书链与 cloudflare-dns.com。没有修改系统代理、DNS、hosts、证书库或浏览器配置。

## 查看结果

- [全部331项总表](all_results.md) / [CSV](all_results.csv)：按精确主机名检索。
- [完整证据包](all_results.zip)：包含 all_results.json、5,107条逐连接日志、DNS日志、公开服务器证书、环境与来源清单。ZIP中的SHA256SUMS校验其内容。
- [统计JSON](all_results_summary.json)：319个主机取得目标地址并完成探测；12个无可测公网地址。

成功判据采用用户最终要求：同IP、原HTTP Host、同请求和TLS设置，省略/替换后至少三轮收到任意有效HTTP状态即可，包括301/403/404，不要求200或业务内容恢复。

|调整能力|主机数|
|---|---:|
|所测原生IP省略成功且证书通过|91|
|所测原生IP省略成功、需证书例外|50|
|省略成功但有IP/证书条件|51|
|替换已验证、未验证省略成功|3|
|调整仅间歇成功|44|
|已测调整未取得HTTP|80|
|无可测公网地址|12|
|合计|331|

原始SNI正常也保留在能力名单；其中94个主机另外具有三轮同IP原始SNI握手失败、调整后HTTP可达的证据。兼容能力与本出口是否需要绕过分别记录。不能据此断言已证实网络封锁或保证其他出口效果。DNS污染未做运营商DNS对照，保持未判定。未测试HTTP/3/QUIC、完整应用功能或Chromium特有验证策略。

## 配置候选

- [省略且证书通过的91项](capability_omit_sni_hosts.json)
- [省略需证书例外的50项](capability_certificate_exception_candidates.json)：不是自动批准的全SSL错误放行名单。
- [IP/证书条件](capability_conditional_hosts.json)
- [替代SNI与逐IP证据](capability_replace_sni_map.json)

现有代码和运行名单没有被修改。原始SNI可达122项的专项分析见[normal_122_report.md](normal_122_report.md)。原应用内容标准下203项的审计见[unresolved_203_reasons.md](unresolved_203_reasons.md)，它使用历史标准，不能代替当前总表。

## 重算现有证据

Python 3.11 标准库；实际Python/OpenSSL/系统版本见environment.json。先解压完整包到本目录，然后重算，无联网：

```bash
python3 -m zipfile -e all_results.zip .
python3 analyze.py
python3 analyze_http_reachability.py
python3 validate_http_reachability.py
python3 analyze_sni_capability.py
python3 export_all_results.py
python3 validate.py
```

analyze.py先建立历史应用内容视角的results.json供后续脚本读取；最终连接标准结果以all_results.*为准。不要将旧标准的omit_sni_hosts.json与capability_omit_sni_hosts.json混用。

## 重新联网测量

另建本目录副本，先归档并清空旧raw目录，删除content_done等完成标记，避免混合不同批次。使用已冻结的candidates.json，不需运行依赖旧研究目录的expand.py build。运行probe.py environment、expand.py prepare、ssl_confirm.py、expand.py run；将main_done写为complete后运行content_followup.py，再按上面的顺序重算。详细请求参数见README-reproduce.md及脚本。所有请求为原始socket直连，不使用环境代理。

来源快照与固定commit/采集时间保存在sources及source_manifest.json。SHA256SUMS校验本次提交的研究文件。本公开版隐藏测试出口与本地接口信息，保留公开目标响应；没有使用登录凭据或Cookie。详见仓库根目录PRIVACY.md。
