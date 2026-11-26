# 全量候选与证书错误复核

此目录是上一轮 sni-study-20261126 的补充，保留原报告不覆盖。候选331个，其中292个是上一轮只提取来源、没有目标探测的候选。本轮对所有331个重新尝试经过认证的DoH，并对取得的公网目标地址进行三轮TCP/TLS/HTTP对照。

依赖：Python3.11标准库、系统OpenSSL/系统CA；实际版本和环境见environment.json。无需安装证书、修改hosts/DNS/系统代理。所有测量使用原始socket连接IP，忽略环境代理。源规则沿用已固定commit和采集哈希的sources、source_manifest.json。

## 命令

新建副本后，将旧 raw 日志移到副本外归档，并移除 main_done、ssl_focus_done、content_done 标记，防止混合不同批次证据。在副本目录运行：

```bash
python3 probe.py environment
python3 expand.py prepare
python3 ssl_confirm.py
python3 expand.py run
python3 -c "from pathlib import Path; Path('main_done').write_text('complete')"
python3 content_followup.py
python3 analyze.py
python3 validate.py
python3 report.py
```

candidates.json为可重跑的精确样本，不用重新执行build。expand.py build从上一轮冻结规则提取候选和替代SNI；如果只复制本目录，没有相邻旧目录，请直接用已有candidates.json。run_when_ready.py仅用于本次等待解析完成的自动调度。

ssl_confirm.py针对Scratch、Gist做180秒轮间冷却的独立证书复核，使用上一轮有来源的IP；其IP来源明确标为旧解析/规则地址。主批次同IP会等待独立复核完成，避免交叉干扰。单独重跑主批次前，如果不运行ssl_confirm.py，应创建内容为skip的ssl_focus_done标记，避免等待旧复核任务。

## 方法

DoH连接104.16.248.249或104.16.249.249，完全不发server_name、保留Host:cloudflare-dns.com；用系统CA验证证书链，再独立验证cloudflare-dns.com，全部通过才接受JSON应答。不用curl -k，不回退系统DNS。每主机最多前2个A、首个AAAA，并在规则明确提供时测一个规则地址；无DNS地址或非公网/sinkhole地址单独记录，不能声称做过TCP测试。

每个目标IP单独分组，组内串行，最多10个不同IP并行。每主机同一IP上保持原始Host/同一路径/相同请求头/TLS配置，交错B省略与C规则替代，A原始SNI放在该主机最后，减少其重置对同主机B/C的影响。重复3轮，轮间75秒。共享IP的其他主机可能受到先前RST残留影响：原始模式连TCP都没建立时，不会仅凭B成功声称SNI因果关系。必要候选另做180秒冷却复核。

每次GET最多32KiB，读超时8秒、TCP超时6秒。响应头、内容前缀、MIME、SHA256、文件魔数/页面标题分开保存；不使用登录凭据/Cookie，不自动跟随重定向。没有验证有效资源的404、403、登录页、验证码、默认站点等都不计应用恢复。部分主机只验证到公开robots.txt、静态文件或页面前缀，不能推广到整站。

## “忽略SSL错误后可访问”的含义

TLS握手先正常验证证书链，独立按HTTP原始主机名校验名称。若只是名称不匹配，仍在同一连接中读取HTTP用于诊断，并明确设置insecure_probe=true：这证明只放宽名称检查已经足够，不必同时关闭链/有效期检查。

如果正常链验证失败，才额外建立明确的CERT_NONE诊断连接，保存第一次严格校验的具体错误。诊断连接的chain字段为null（没有验证），不会把未验证误写为验证通过或链无效。

ssl_bypass_verified.json仅包含同IP、同资源、同模式至少3轮发生真实证书错误、忽略后内容验证成功的记录。区别：

- observed_recovery_over_original_transport=true：同IP原始SNI三轮均在TCP已建立后的TLS失败，调整SNI+证书例外获得应用响应；仍只说明本出口观察。
- original_sni_standard_already_works=true：原始SNI本就正常，省略/替换反而需要证书例外，不建议因此干预。
- 两者都false：存在原始模式不稳定、共享IP残留或对照不足，不能判定是必要例外。

证书错误和网络握手失败是不同问题。忽略证书错误不能修复TCP不可达、TLS告警、RST或应用403。此文件是经验证的诊断能力与候选，不是自动批准放行所有SSL错误。没有修改浏览器补丁或启用任何例外。

Python/OpenSSL信任检查不等价于Chromium完整CT/吊销策略。未测试HTTP/2、HTTP/3/QUIC或其他网络。

首轮结束后在全体任务已完成的轮间冷却点恢复第二/三轮（round_boundary_resume.json），后续大共享IP组先调度，网络请求内容和超时未变。仅增强返回HTML标题和gzip解码的记录；服务器可能无视identity要求强制压缩。wire_body_sha256记录原始传输内容哈希，解码后内容哈希另存，所有哈希仅代表采集范围/前缀。

content_followup.py在主批次结束且冷却180秒后，对此前已做3轮但缺少解码/深层标题证据的同IP同资源增加第4轮；Docker新robots.txt资源单独做3轮。最终证书绕过能力按相同IP、Host、路径、SNI聚合，保留每次experiment字段，不混合IP得出结论。内容验证增强不改变HTTP请求。
