# 原203项原因审计与内容校验更正

本次只复核已有5107条记录，没有重新联网。

- 原203项按主要原因分成：重定向未跟进98、TLS从未完成52、仅HTTP错误36、原内容校验未通过7、有成功但稳定性或归因不足10。
- cn.vuejs.org：修正Vue.js品牌匹配。104.21.55.229上原始SNI三轮证书有效且正确页面，分类由inconclusive更正normal。
- api.steampowered.com：GetServerInfo正常返回servertime/servertimestring，不能要求通用response/name字段。修正内容识别后仍未达同IP三轮成功，分类不变。
- dashboard.twitch.tv：识别Creator Dashboard标题及Twitch元信息，只证明公开页面壳，不能验证登录后功能；各IP不足三轮，分类不变。
- collector.github.com及githubapp.com原始SNI三轮证书有效、HTTP200；前者仅图标页，后者仅OK。公开根路径可达，不应将旧inconclusive解释成封锁。
- store.steampowered.com省略与替换均3/3标准成功，原始2/3，另一轮TLS完成后读取超时：未证实调整必要性，而非调整无效。

当前全量分类：normal39、omit_sni11、both4、other_failure54、inconclusive223，replace_sni/dns_or_ip_only为0。分离证书候选、无公网地址等之后，原H组从203变成202。

unresolved_203_reasons.md/CSV/JSON逐项列出原203项原因；previous_203_hosts.json和previous_203_results.json冻结审计前样本。all_331_hosts及results.json为修正后数据。原始探测日志未改。
