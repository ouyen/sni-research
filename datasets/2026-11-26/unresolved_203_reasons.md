# 原203个证据不足主机：逐项原因审计

本表审计上一版的固定203个主机，未重新联网。原因分组基于原始分类快照，修正后的分类另列。每个主机只进入一个主要原因组，但可能同时有其他故障。不能把HTTP重定向或根路径404直接判为网络封锁。

## 有重定向但未验证最终资源：98个

### 1lib.sk

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|216.146.31.1|/|omit|{'HTTP307': 3}|0/3|https://1lib.sk/|
|216.146.31.1|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### amazon.co.jp

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.246.95.183|/|omit|{'HTTP301': 3}|0/3|https://www.amazon.co.jp/|
|18.246.95.183|/|original|{'TLS未完成': 3}|0/3||
|18.246.98.187|/|omit|{'HTTP301': 3}|0/3|https://www.amazon.co.jp/|
|18.246.98.187|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### app.twitch.tv

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.66.167|/|omit|{'HTTP302': 1, 'TLS未完成': 2}|0/3|https://www.twitch.tv/downloads|
|151.101.66.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP302': 3}|0/3|https://www.twitch.tv/downloads|
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### arkoselabs.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|13.249.182.92|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.92|/|original|{'HTTP301': 3}|0/3|https://www.arkoselabs.com/|
|13.249.182.62|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.62|/|original|{'HTTP301': 3}|0/3|https://www.arkoselabs.com/|

完整错误原文与逐次证据行号见同名JSON。

### bbc.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2a04:4e42:200::81|/|omit|{'HTTP301': 3}|0/3|https://www.bbc.com/|
|2a04:4e42:200::81|/|original|{'TLS未完成': 3}|0/3||
|151.101.192.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.192.81|/|original|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### blog.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.232|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://discord.com/blog/|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'HTTP302': 2, 'TLS未完成': 1}|0/3|https://discord.com/blog/|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### canary.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.130.233|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://canary.discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'HTTP301': 1, 'TLS未完成': 2}|0/3|https://canary.discord.com/|
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### checkout.steampowered.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|184.85.228.18|/|omit|{'HTTP302': 3}|0/3|https://store.steampowered.com/|
|184.85.228.18|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://store.steampowered.com/|
|184.85.228.18|/|original|{'HTTP302': 3}|0/3|https://store.steampowered.com/|

完整错误原文与逐次证据行号见同名JSON。

### classroom.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.113.17|/|omit|{'HTTP301': 3}|0/3|https://github.com/orgs/community/discussions/205975|
|140.82.113.17|/|original|{'HTTP301': 3}|0/3|https://github.com/orgs/community/discussions/205975|

完整错误原文与逐次证据行号见同名JSON。

### community.cloudflare.steamstatic.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:1406:bc00:53::b81e:94ca|/public/shared/css/motiva_sans.css|omit|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|
|2600:1406:bc00:53::b81e:94ca|/public/shared/css/motiva_sans.css|original|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|
|96.7.181.39|/public/shared/css/motiva_sans.css|omit|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|
|96.7.181.39|/public/shared/css/motiva_sans.css|original|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|
|96.7.181.20|/public/shared/css/motiva_sans.css|omit|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|
|96.7.181.20|/public/shared/css/motiva_sans.css|original|{'HTTP301': 3}|0/3|https://community.steamstatic.com/public/shared/css/motiva_sans.css|

完整错误原文与逐次证据行号见同名JSON。

### desktop.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.109.153|/|omit|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|
|185.199.109.153|/|original|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|
|2606:50c0:8000::153|/|omit|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|
|2606:50c0:8000::153|/|original|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://github.com/apps/desktop|

完整错误原文与逐次证据行号见同名JSON。

### developer.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.109.153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com/|
|185.199.109.153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com/|
|2606:50c0:8000::153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com/|
|2606:50c0:8000::153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com/|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com/|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com/|

完整错误原文与逐次证据行号见同名JSON。

### discord.gg

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.130.234|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://discord.com|
|162.159.130.234|/|original|{'TLS未完成': 3}|0/3||
|162.159.136.234|/|omit|{'HTTP301': 3}|0/3|https://discord.com|
|162.159.136.234|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.134.233|/|omit|{'HTTP301': 3}|0/3|https://discord.com/|
|162.159.134.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.133.233|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://discord.com/|
|162.159.133.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'TLS未完成': 1, 'HTTP301': 2}|0/3|https://discord.com/|
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### docker.io

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|184.196.61.15|/|omit|{'HTTP302': 3}|0/3|https://www.docker.com/|
|184.196.61.15|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://www.docker.com/|
|184.196.61.15|/|original|{'TLS未完成': 3}|0/3||
|34.235.79.118|/|omit|{'HTTP302': 3}|0/3|https://www.docker.com/|
|34.235.79.118|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://www.docker.com/|
|34.235.79.118|/|original|{'TLS未完成': 3}|0/3||
|2600:1f18:2148:bc00:3c5a:6582:ebd6:8e5b|/|omit|{'HTTP302': 3}|0/3|https://www.docker.com/|
|2600:1f18:2148:bc00:3c5a:6582:ebd6:8e5b|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://www.docker.com/|
|2600:1f18:2148:bc00:3c5a:6582:ebd6:8e5b|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### docs.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.108.154|/|omit|{'HTTP302': 3}|0/3|/en|
|185.199.108.154|/|original|{'HTTP302': 3}|0/3|/en|
|185.199.111.154|/|omit|{'HTTP302': 3}|0/3|/en|
|185.199.111.154|/|original|{'HTTP302': 3}|0/3|/en|
|2606:50c0:8003::154|/|omit|{'HTTP302': 2, 'TCP未建立': 1}|0/3|/en|
|2606:50c0:8003::154|/|original|{'HTTP302': 3}|0/3|/en|

完整错误原文与逐次证据行号见同名JSON。

### dropbox.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.125.248.18|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://www.dropbox.com/|
|162.125.248.18|/|omit|{'HTTP301': 3}|0/3|https://www.dropbox.com/|
|162.125.248.18|/|original|{'TLS未完成': 3}|0/3||
|2620:100:6040:18::a27d:f812|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://www.dropbox.com/|
|2620:100:6040:18::a27d:f812|/|omit|{'HTTP301': 3}|0/3|https://www.dropbox.com/|
|2620:100:6040:18::a27d:f812|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### dropboxapi.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.125.248.21|/|omit|{'HTTP404': 3}|0/3||
|162.125.248.21|/|original|{'HTTP301': 3}|0/3|https://dropbox.com/developers|
|2620:100:6040:21::a27d:f815|/|omit|{'HTTP404': 3}|0/3||
|2620:100:6040:21::a27d:f815|/|original|{'HTTP301': 3}|0/3|https://dropbox.com/developers|

完整错误原文与逐次证据行号见同名JSON。

### education.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.112.22|/|omit|{'HTTP302': 3}|0/3|https://github.com/education|
|140.82.112.22|/|original|{'HTTP302': 3}|0/3|https://github.com/education|

完整错误原文与逐次证据行号见同名JSON。

### enterprise.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.112.21|/|omit|{'HTTP301': 3}|0/3|https://github.com/enterprise|
|140.82.112.21|/|original|{'HTTP301': 3}|0/3|https://github.com/enterprise|

完整错误原文与逐次证据行号见同名JSON。

### epochtimes.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|130.211.7.151|/|omit|{'HTTP301': 3}|0/3|https://www.epochtimes.com/|
|130.211.7.151|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### euronews.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|54.220.37.151|/|omit|{'HTTP301': 3}|0/3|https://www.euronews.com:443/|
|54.220.37.151|/|original|{'TLS未完成': 3}|0/3||
|54.194.101.53|/|omit|{'HTTP301': 3}|0/3|https://www.euronews.com:443/|
|54.194.101.53|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### exhentai.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.21.56.202|/|omit|{'TLS未完成': 3}|0/3||
|104.21.56.202|/|original|{'TLS未完成': 3}|0/3||
|172.67.187.219|/|omit|{'TLS未完成': 3}|0/3||
|172.67.187.219|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:3034::6815:38ca|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3034::6815:38ca|/|original|{'TLS未完成': 3}|0/3||
|178.175.128.252|/|omit|{'HTTP302': 3}|0/3|https://forums.e-hentai.org/remoteapi.php?ex=MTc5NTY5MTM2OC1kYTZkYWY4ZjFj; https://forums.e-hentai.org/remoteapi.php?ex=MTc5NTY5MjI2MS0xNjhlYjBmZTUx; https://forums.e-hentai.org/remoteapi.php?ex=MTc5NTY5MjczMy1lZjdlYmJmZjc1|
|178.175.128.252|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### fdroid.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|37.218.243.72|/|omit|{'HTTP301': 3}|0/3|https://f-droid.org/|
|37.218.243.72|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://f-droid.org/|
|37.218.243.72|/|original|{'HTTP301': 3}|0/3|https://f-droid.org/|
|65.21.79.229|/|omit|{'HTTP301': 3}|0/3|https://f-droid.org/|
|65.21.79.229|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://f-droid.org/|
|65.21.79.229|/|original|{'HTTP301': 3}|0/3|https://f-droid.org/|
|2a00:c6c0:0:155:1::1|/|omit|{'HTTP301': 3}|0/3|https://f-droid.org/|
|2a00:c6c0:0:155:1::1|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://f-droid.org/|
|2a00:c6c0:0:155:1::1|/|original|{'HTTP301': 3}|0/3|https://f-droid.org/|

完整错误原文与逐次证据行号见同名JSON。

### feedback.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.232|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://support.discord.com/hc/en-us|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 1, 'HTTP301': 2}|0/3|https://support.discord.com/hc/en-us|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### files.nexus-cdn.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|89.187.185.168|/|omit|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=normal|
|89.187.185.168|/|original|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=normal|

完整错误原文与逐次证据行号见同名JSON。

### g.static.mega.co.nz

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|94.24.37.161|/|omit|{'HTTP301': 3}|0/3|https://mega.io/|
|94.24.37.161|/|original|{'HTTP301': 3}|0/3|https://mega.io/|
|66.203.127.23|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://mega.io/|
|66.203.127.23|/|original|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://mega.io/|
|2001:678:25c:2215::552|/|omit|{'HTTP301': 1, 'TLS未完成': 2}|0/3|https://mega.io/|
|2001:678:25c:2215::552|/|original|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://mega.io/|

完整错误原文与逐次证据行号见同名JSON。

### github.dev

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|20.99.227.183|/|omit|{'TLS未完成': 3, 'HTTP302': 3}|0/3|https://vscode.dev/github/|
|20.99.227.183|/|original|{'HTTP302': 3}|0/3|https://vscode.dev/github/|

完整错误原文与逐次证据行号见同名JSON。

### github.io

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.111.153|/|omit|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.111.153|/|original|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://pages.github.com/|

完整错误原文与逐次证据行号见同名JSON。

### githubstatus.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.110.153|/|omit|{'HTTP301': 3}|0/3|https://www.githubstatus.com|
|185.199.110.153|/|original|{'HTTP301': 3}|0/3|https://www.githubstatus.com|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://www.githubstatus.com|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://www.githubstatus.com|

完整错误原文与逐次证据行号见同名JSON。

### guides.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.109.153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com|
|185.199.109.153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com|
|2606:50c0:8000::153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com|
|2606:50c0:8000::153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://docs.github.com|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://docs.github.com|

完整错误原文与逐次证据行号见同名JSON。

### hcaptcha.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.19.229.21|/|omit|{'HTTP302': 3}|0/3|https://www.hcaptcha.com/|
|104.19.229.21|/|original|{'HTTP302': 3}|0/3|https://www.hcaptcha.com/|
|104.19.230.21|/|omit|{'HTTP302': 3}|0/3|https://www.hcaptcha.com/|
|104.19.230.21|/|original|{'HTTP302': 3}|0/3|https://www.hcaptcha.com/|

完整错误原文与逐次证据行号见同名JSON。

### help.steampowered.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.48.179.56|/|omit|{'HTTP302': 3}|0/3|https://help.steampowered.com/en/|
|23.48.179.56|/|original|{'HTTP302': 3}|0/3|https://help.steampowered.com/en/|

完整错误原文与逐次证据行号见同名JSON。

### i.imgur.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|199.232.192.193|/|omit|{'HTTP302': 3}|0/3|https://imgur.com/|
|199.232.192.193|/|original|{'TLS未完成': 3}|0/3||
|199.232.196.193|/|omit|{'HTTP302': 3}|0/3|https://imgur.com/|
|199.232.196.193|/|original|{'TLS未完成': 3}|0/3||
|151.101.196.193|/|omit|{'HTTP302': 3}|0/3|https://imgur.com/|
|151.101.196.193|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### i.stack.imgur.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|198.252.206.17|/|omit|{'TLS未完成': 3}|0/3||
|198.252.206.17|/|original|{'TLS未完成': 3}|0/3||
|151.101.196.193|/|omit|{'HTTP301': 3}|0/3|https://i.stack.imgur.com/|
|151.101.196.193|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### i18n.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.136.232|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://crowdin.com/|
|162.159.136.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.135.232|/|omit|{'HTTP302': 2, 'TLS未完成': 1}|0/3|https://crowdin.com/|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### instagram.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2a03:2880:f20d:1e5:face:b00c:0:4420|/|omit|{'HTTP301': 3}|0/3|https://www.instagram.com/|
|2a03:2880:f20d:1e5:face:b00c:0:4420|/|original|{'TLS未完成': 3}|0/3||
|157.240.11.174|/|omit|{'TLS未完成': 3}|0/3||
|157.240.11.174|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### jsd.proxy.aks.moe

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|206.237.16.120|/|omit|{'TLS未完成': 3, 'HTTP301': 3}|0/3|https://www.jsdelivr.com|
|206.237.16.120|/|original|{'TLS未完成': 3, 'HTTP301': 3}|0/3|https://www.jsdelivr.com|

完整错误原文与逐次证据行号见同名JSON。

### link.twitch.tv

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|67.199.248.12|/|omit|{'HTTP301': 3}|0/3|https://www.twitch.tv|
|67.199.248.12|/|original|{'TLS未完成': 3}|0/3||
|67.199.248.13|/|omit|{'HTTP301': 3}|0/3|https://www.twitch.tv|
|67.199.248.13|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### login.docker.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.64.146.135|/|omit|{'TLS未完成': 3}|0/3||
|172.64.146.135|/|original|{'HTTP302': 2, 'TLS未完成': 1}|0/3|https://docker.com/|
|104.18.41.121|/|omit|{'TLS未完成': 3}|0/3||
|104.18.41.121|/|original|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://docker.com/|
|2a06:98c1:310d::6812:2979|/|omit|{'TLS未完成': 3}|0/3||
|2a06:98c1:310d::6812:2979|/|original|{'HTTP302': 3}|0/3|https://docker.com/|

完整错误原文与逐次证据行号见同名JSON。

### login.steampowered.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.43.51.109|/|omit|{'TLS未完成': 3}|0/3||
|23.43.51.109|/|original|{'HTTP302': 3}|0/3|https://store.steampowered.com/|
|23.43.51.103|/|omit|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|23.43.51.103|/|original|{'HTTP302': 3}|0/3|https://store.steampowered.com/|

完整错误原文与逐次证据行号见同名JSON。

### mediawiki.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|208.80.153.224|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.mediawiki.org/|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.mediawiki.org/|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.mediawiki.org/|
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### merch.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.130.233|/|omit|{'TLS未完成': 2, 'HTTP302': 1}|0/3|https://merch.discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ms-sso.copilot.microsoft.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|20.190.190.195|/|omit|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|20.190.190.195|/|replace:microsoft.com|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|20.190.190.195|/|original|{'TLS未完成': 3}|0/3||
|20.190.190.196|/|omit|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|20.190.190.196|/|replace:microsoft.com|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|20.190.190.196|/|original|{'TLS未完成': 3}|0/3||
|2603:1037:1:128::9|/|omit|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|2603:1037:1:128::9|/|replace:microsoft.com|{'HTTP302': 3}|0/3|https://www.office.com/login#|
|2603:1037:1:128::9|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### music.twitch.tv

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.66.167|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://www.twitch.tv/music|
|151.101.66.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP302': 1, 'TLS未完成': 2}|0/3|https://www.twitch.tv/music|
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### nexusmods.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.64.145.202|/|omit|{'TLS未完成': 3}|0/3||
|172.64.145.202|/|original|{'HTTP301': 3}|0/3|https://www.nexusmods.com/|
|104.18.42.54|/|omit|{'TLS未完成': 3}|0/3||
|104.18.42.54|/|original|{'HTTP301': 3}|0/3|https://www.nexusmods.com/|

完整错误原文与逐次证据行号见同名JSON。

### onedrive.live.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|13.107.137.11|/|omit|{'HTTP302': 3}|0/3|https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage|
|13.107.137.11|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage|
|13.107.137.11|/|original|{'TLS未完成': 3}|0/3||
|13.107.139.11|/|omit|{'HTTP302': 3}|0/3|https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage|
|13.107.139.11|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage|
|13.107.139.11|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### packages.elastic.co

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|34.120.127.130|/|omit|{'HTTP302': 3}|0/3|https://www.elastic.co/downloads/|
|34.120.127.130|/|original|{'HTTP302': 3}|0/3|https://www.elastic.co/downloads/|
|2600:1901:0:1d7::|/|omit|{'HTTP302': 3}|0/3|https://www.elastic.co/downloads/|
|2600:1901:0:1d7::|/|original|{'HTTP302': 3}|0/3|https://www.elastic.co/downloads/|

完整错误原文与逐次证据行号见同名JSON。

### partner.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.113.17|/|omit|{'HTTP301': 3}|0/3|https://github.com/partners/|
|140.82.113.17|/|original|{'HTTP301': 3}|0/3|https://github.com/partners/|

完整错误原文与逐次证据行号见同名JSON。

### pax.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.232|/|omit|{'HTTP302': 3}|0/3|https://discord.com/|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 2, 'HTTP302': 1}|0/3|https://discord.com/|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### pax.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### pinimg.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.192.84|/|omit|{'HTTP308': 3}|0/3|https://www.pinterest.com/|
|151.101.192.84|/|original|{'HTTP308': 3}|0/3|https://www.pinterest.com/|
|151.101.0.84|/|omit|{'HTTP308': 2, 'TLS未完成': 1}|0/3|https://www.pinterest.com/|
|151.101.0.84|/|original|{'TLS未完成': 2, 'HTTP308': 1}|0/3|https://www.pinterest.com/|

完整错误原文与逐次证据行号见同名JSON。

### pinterest.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.128.84|/|omit|{'HTTP308': 3}|0/3|https://www.pinterest.com/|
|151.101.128.84|/|original|{'TLS未完成': 3}|0/3||
|151.101.0.84|/|omit|{'HTTP308': 3}|0/3|https://www.pinterest.com/|
|151.101.0.84|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### pinterest.info

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.64.84|/|omit|{'HTTP308': 3}|0/3|https://www.pinterest.info/|
|151.101.64.84|/|original|{'HTTP308': 3}|0/3|https://www.pinterest.info/|
|151.101.0.84|/|omit|{'TLS未完成': 2, 'HTTP308': 1}|0/3|https://www.pinterest.info/|
|151.101.0.84|/|original|{'TLS未完成': 2, 'HTTP308': 1}|0/3|https://www.pinterest.info/|

完整错误原文与逐次证据行号见同名JSON。

### pixiv.net

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|210.140.139.158|/|omit|{'HTTP301': 3}|0/3|https://www.pixiv.net/|
|210.140.139.158|/|original|{'TLS未完成': 3}|0/3||
|210.140.139.155|/|omit|{'HTTP301': 3}|0/3|https://www.pixiv.net/|
|210.140.139.155|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### player.twitch.tv

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.194.167|/|omit|{'HTTP302': 3}|0/3|/embed-error.html?errorCode=NoParent&content=player.twitch.tv%2F|
|151.101.194.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP302': 2, 'TLS未完成': 1}|0/3|/embed-error.html?errorCode=NoParent&content=player.twitch.tv%2F|
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ppa.launchpad.net

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.125.189.186|/|omit|{'HTTP302': 3}|0/3|https://launchpad.net|
|185.125.189.186|/|original|{'HTTP302': 3}|0/3|https://launchpad.net|
|185.125.189.187|/|omit|{'HTTP302': 3}|0/3|https://launchpad.net|
|185.125.189.187|/|original|{'HTTP302': 3}|0/3|https://launchpad.net|
|2620:2d:4000:1009::12c|/|omit|{'HTTP302': 3}|0/3|https://launchpad.net|
|2620:2d:4000:1009::12c|/|original|{'HTTP302': 3}|0/3|https://launchpad.net|

完整错误原文与逐次证据行号见同名JSON。

### premium-files.nexus-cdn.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|89.187.185.168|/|omit|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=premium|
|89.187.185.168|/|original|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=premium|

完整错误原文与逐次证据行号见同名JSON。

### printer.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.232|/|omit|{'TLS未完成': 2, 'HTTP302': 1}|0/3|https://www.youtube.com/watch?v=jeg_TJvkSjg|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'HTTP302': 2, 'TLS未完成': 1}|0/3|https://www.youtube.com/watch?v=jeg_TJvkSjg|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### printer.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'HTTP302': 3}|0/3|https://www.youtube.com/watch?v=jeg_TJvkSjg|
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'HTTP302': 3}|0/3|https://www.youtube.com/watch?v=jeg_TJvkSjg|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ptb.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.130.233|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://ptb.discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'HTTP301': 3}|0/3|https://ptb.discord.com/|
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### qa.nicovideo.jp

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|124.146.170.109|/|omit|{'HTTP302': 3}|0/3|https://qa.nicovideo.jp/?site_domain=default|
|124.146.170.109|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### raw.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2606:50c0:8003::154|/|omit|{'HTTP301': 3}|0/3|https://raw.githubusercontent.com/|
|2606:50c0:8003::154|/|original|{'HTTP301': 3}|0/3|https://raw.githubusercontent.com/|
|185.199.108.133|/|omit|{'HTTP301': 3}|0/3|https://raw.githubusercontent.com/|
|185.199.108.133|/|original|{'HTTP301': 3}|0/3|https://raw.githubusercontent.com/|
|185.199.110.133|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://raw.githubusercontent.com/|
|185.199.110.133|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://raw.githubusercontent.com/|

完整错误原文与逐次证据行号见同名JSON。

### raw.incept.pw

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.21.38.43|/|omit|{'TLS未完成': 3}|0/3||
|104.21.38.43|/|original|{'HTTP302': 3}|0/3|https://incept.pw/|
|2606:4700:3031::ac43:dac6|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3031::ac43:dac6|/|original|{'HTTP302': 2, 'TLS未完成': 1}|0/3|https://incept.pw/|
|172.67.218.198|/|omit|{'TLS未完成': 3}|0/3||
|172.67.218.198|/|original|{'HTTP302': 2, 'TLS完成但无HTTP': 1}|0/3|https://incept.pw/|

完整错误原文与逐次证据行号见同名JSON。

### reddit.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.1.140|/|omit|{'TLS未完成': 3}|0/3||
|151.101.1.140|/|replace:baidu.com|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|151.101.1.140|/|original|{'TLS未完成': 3}|0/3||
|2a04:4e42:200::396|/|omit|{'HTTP301': 3}|0/3|https://www.reddit.com/|
|2a04:4e42:200::396|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://www.reddit.com/|
|2a04:4e42:200::396|/|original|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|omit|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|replace:baidu.com|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### redditmedia.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2a04:4e42:600::396|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://www.reddit.com/|
|2a04:4e42:600::396|/|omit|{'HTTP301': 3}|0/3|https://www.reddit.com/|
|2a04:4e42:600::396|/|original|{'TLS未完成': 3}|0/3||
|151.101.193.140|/|replace:baidu.com|{'TLS未完成': 3}|0/3||
|151.101.193.140|/|omit|{'TLS未完成': 3}|0/3||
|151.101.193.140|/|original|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|replace:baidu.com|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|omit|{'TLS未完成': 3}|0/3||
|151.101.129.140|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### resources.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2606:50c0:8000::154|/|omit|{'HTTP308': 3}|0/3|https://github.com/resources|
|2606:50c0:8000::154|/|original|{'HTTP308': 3}|0/3|https://github.com/resources|
|185.199.111.133|/|omit|{'HTTP308': 3}|0/3|https://github.com/resources|
|185.199.111.133|/|original|{'HTTP308': 3}|0/3|https://github.com/resources|
|185.199.108.133|/|omit|{'HTTP308': 3}|0/3|https://github.com/resources|
|185.199.108.133|/|original|{'HTTP308': 3}|0/3|https://github.com/resources|

完整错误原文与逐次证据行号见同名JSON。

### services.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.114.18|/|omit|{'HTTP301': 3}|0/3|https://github.com/services/|
|140.82.114.18|/|original|{'HTTP301': 3}|0/3|https://github.com/services/|

完整错误原文与逐次证据行号见同名JSON。

### singlelogin.re

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|176.123.7.105|/|omit|{'TLS未完成': 3, 'HTTP503': 3}|0/3||
|176.123.7.105|/|original|{'TLS未完成': 3}|0/3||
|103.224.182.238|/|omit|{'TLS未完成': 3, 'HTTP302': 3}|0/3|https://ww38.singlelogin.re/|
|103.224.182.238|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### startpage.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|67.63.52.232|/|omit|{'HTTP303': 3}|0/3|https://www.startpage.com/|
|67.63.52.232|/|replace:www.baidu.com|{'HTTP303': 3}|0/3|https://www.startpage.com/|
|67.63.52.232|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### status.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.136.232|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://discordstatus.com/|
|162.159.136.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.135.232|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://discordstatus.com/|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://discordstatus.com/|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### status.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'HTTP301': 1, 'TLS未完成': 2}|0/3|https://status.discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### store.ubisoft.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.16.141.137|/|omit|{'TLS未完成': 3}|0/3||
|104.16.141.137|/|original|{'HTTP302': 3}|0/3|https://store.ubisoft.com/cn/|
|104.16.140.137|/|omit|{'TLS未完成': 3}|0/3||
|104.16.140.137|/|original|{'HTTP302': 3}|0/3|https://store.ubisoft.com/cn/|

完整错误原文与逐次证据行号见同名JSON。

### streamkit.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.232|/|omit|{'TLS未完成': 2, 'HTTP302': 1}|0/3|https://discord.com/streamkit|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://discord.com/streamkit|
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### streamkit.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://streamkit.discord.com/|
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### support.discord.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.137.232|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://support.discord.com/hc|
|162.159.137.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.136.232|/|omit|{'HTTP302': 3}|0/3|https://support.discord.com/hc|
|162.159.136.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.135.232|/|omit|{'TLS未完成': 1, 'HTTP302': 2}|0/3|https://support.discord.com/hc|
|162.159.135.232|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### support.discordapp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://support.discord.com/|
|162.159.129.233|/|original|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|162.159.130.233|/|omit|{'TLS未完成': 2, 'HTTP301': 1}|0/3|https://support.discord.com/|
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### support.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.111.133|/|omit|{'HTTP302': 3}|0/3|https://help.github.com/|
|185.199.111.133|/|original|{'HTTP302': 3}|0/3|https://help.github.com/|
|185.199.108.133|/|omit|{'HTTP302': 3}|0/3|https://help.github.com/|
|185.199.108.133|/|original|{'HTTP302': 3}|0/3|https://help.github.com/|

完整错误原文与逐次证据行号见同名JSON。

### supporter-files.nexus-cdn.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|89.187.185.168|/|omit|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=supporter|
|89.187.185.168|/|original|{'HTTP302': 3}|0/3|http://www.nexusmods.com/CDN/e403/?ip=[REDACTED_LOCAL_IDENTITY]&user_id=&req=/&expires=&md5=&rip=&ctype=supporter|

完整错误原文与逐次证据行号见同名JSON。

### twitch.tv

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.130.167|/|omit|{'HTTP301': 3}|0/3|https://www.twitch.tv/|
|151.101.130.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP301': 2, 'TLS未完成': 1}|0/3|https://www.twitch.tv/|
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### uploads.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.182.252.130|/|omit|{'HTTP302': 3}|0/3|https://github.com|
|172.182.252.130|/|original|{'HTTP302': 3}|0/3|https://github.com|

完整错误原文与逐次证据行号见同名JSON。

### uptodown.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|51.210.117.80|/|omit|{'HTTP301': 3}|0/3|https://www.uptodown.com/|
|51.210.117.80|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### vercel.app

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|216.198.79.67|/|omit|{'HTTP308': 3}|0/3|https://vercel.com|
|216.198.79.67|/|original|{'TLS未完成': 3}|0/3||
|64.29.17.67|/|omit|{'HTTP308': 3}|0/3|https://vercel.com|
|64.29.17.67|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### vimeo.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.138.60|/|omit|{'HTTP302': 3}|0/3|https://vimeo.com/watch-home?lohp=1|
|162.159.138.60|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.61|/|omit|{'HTTP302': 3}|0/3|https://vimeo.com/watch-home?lohp=1|
|162.159.128.61|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikibooks.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikibooks.org/|
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 1, 'TLS完成但无HTTP': 1, 'HTTP301': 1}|0/3|https://www.wikibooks.org/|
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikibooks.org/|
|208.80.153.224|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikibooks.org/|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikibooks.org/|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikibooks.org/|
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikidata.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 3}|0/3||
|208.80.153.224|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikidata.org/|
|208.80.153.224|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikidata.org/|
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikidata.org/|
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikidata.org/|
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikimedia.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|198.35.26.224|/|omit|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/|omit|{'TCP未建立': 2, 'HTTP302': 1}|0/3|https://www.wikimedia.org//|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 1, 'TLS完成但无HTTP': 1, 'HTTP302': 1}|0/3|https://www.wikimedia.org//|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP302': 2}|0/3|https://www.wikimedia.org//|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 1, 'TLS未完成': 2}|0/3||
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 2, 'TLS完成但无HTTP': 1}|0/3||
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'HTTP302': 1}|0/3|https://www.wikimedia.org//|

完整错误原文与逐次证据行号见同名JSON。

### wikinews.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikinews.org/|
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/|omit|{'TCP未建立': 1, 'TLS完成但无HTTP': 1, 'HTTP301': 1}|0/3|https://www.wikinews.org/|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikinews.org/|
|208.80.153.224|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikinews.org/|

完整错误原文与逐次证据行号见同名JSON。

### wikipedia.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/|replace:mediawiki.org|{'HTTP301': 3}|0/3|https://www.wikipedia.org/|
|208.80.153.224|/|omit|{'HTTP301': 3}|0/3|https://www.wikipedia.org/|
|208.80.153.224|/|original|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikipedia.org/|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikipedia.org/|
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 1, 'TLS未完成': 2}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikiquote.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikiquote.org/|
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikiquote.org/|
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 3}|0/3||
|208.80.153.224|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikiquote.org/|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikiquote.org/|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikiquote.org/|
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikisource.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|208.80.153.224|/|omit|{'HTTP301': 2, 'TLS完成但无HTTP': 1}|0/3|https://wikisource.org/wiki/Wikisource:Main_Page|
|208.80.153.224|/|original|{'HTTP301': 3}|0/3|https://wikisource.org/wiki/Wikisource:Main_Page|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://wikisource.org/wiki/Wikisource:Main_Page|
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wikiversity.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|omit|{'TLS未完成': 1, 'TCP未建立': 1, 'HTTP301': 1}|0/3|https://www.wikiversity.org/|
|2620:0:863:ed1a::1|/|original|{'TLS未完成': 1, 'TCP未建立': 2}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikiversity.org/|
|208.80.153.224|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikiversity.org/|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wikiversity.org/|

完整错误原文与逐次证据行号见同名JSON。

### wikivoyage.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikivoyage.org/|
|208.80.153.224|/|omit|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikivoyage.org/|
|208.80.153.224|/|original|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wikivoyage.org/|
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 2, 'TLS未完成': 1}|0/3||
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'TLS未完成': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wiktionary.org

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/|omit|{'TCP未建立': 2, 'TLS完成但无HTTP': 1}|0/3||
|2620:0:863:ed1a::1|/|replace:mediawiki.org|{'TCP未建立': 3}|0/3||
|2620:0:863:ed1a::1|/|original|{'TCP未建立': 2, 'TLS完成但无HTTP': 1}|0/3||
|198.35.26.224|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/|omit|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wiktionary.org/|
|208.80.153.224|/|replace:mediawiki.org|{'TCP未建立': 2, 'HTTP301': 1}|0/3|https://www.wiktionary.org/|
|208.80.153.224|/|original|{'TCP未建立': 1, 'HTTP301': 2}|0/3|https://www.wiktionary.org/|

完整错误原文与逐次证据行号见同名JSON。

### wixmp.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.230.63.186|/|omit|{'TLS未完成': 3}|0/3||
|185.230.63.186|/|original|{'HTTP301': 3}|0/3|https://www.wixmp.com/|
|185.230.63.171|/|omit|{'TLS未完成': 3}|0/3||
|185.230.63.171|/|original|{'HTTP301': 3}|0/3|https://www.wixmp.com/|
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### www.github.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|20.172.24.160|/|omit|{'HTTP301': 3}|0/3|https://github.com/|
|20.172.24.160|/|original|{'TLS完成但无HTTP': 2, 'HTTP301': 1}|0/3|https://github.com/|

完整错误原文与逐次证据行号见同名JSON。

### www.github.io

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2606:50c0:8003::153|/|omit|{'HTTP301': 3}|0/3|https://pages.github.com/|
|2606:50c0:8003::153|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://pages.github.com/|
|2606:50c0:8003::153|/|original|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.111.153|/|omit|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.111.153|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.111.153|/|original|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.108.153|/|omit|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.108.153|/|replace:baidu.com|{'HTTP301': 3}|0/3|https://pages.github.com/|
|185.199.108.153|/|original|{'HTTP301': 3}|0/3|https://pages.github.com/|

完整错误原文与逐次证据行号见同名JSON。

### www.steamcommunity.com

收到至少一种3xx，但实验不跟随跳转，也未得到经认可的目标内容；可混有其他错误/连接失败。重定向不自动表示故障。

当前分类：inconclusive。下一步：保留原主机重定向事实，单独测试Location目标的DNS/SNI/证书与资源，不把换Host成功记到原主机。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.14.132.227|/|omit|{'HTTP302': 3}|0/3|https://steamcommunity.com/|
|23.14.132.227|/|replace:baidu.com|{'HTTP302': 3}|0/3|https://steamcommunity.com/|
|23.14.132.227|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

## 所有模式均未取得HTTP响应：52个

### adserver.wenxuecity.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|35.190.31.60|/|omit|{'TLS未完成': 3}|0/3||
|35.190.31.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### aem.dropbox.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|13.249.182.32|/|replace:baidu.com|{'TLS未完成': 3}|0/3||
|13.249.182.32|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.32|/|original|{'TLS未完成': 3}|0/3||
|13.249.182.80|/|replace:baidu.com|{'TLS未完成': 3}|0/3||
|13.249.182.80|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.80|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### affiliate.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:9000:27e0:e400:a:3fb9:5140:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:27e0:e400:a:3fb9:5140:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.66|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.66|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.48|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.48|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### api.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.65.25.102|/|omit|{'TLS未完成': 3}|0/3||
|18.65.25.102|/|original|{'TLS未完成': 3}|0/3||
|18.65.25.59|/|omit|{'TLS未完成': 3}|0/3||
|18.65.25.59|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### appledaily.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.67.206.179|/|omit|{'TLS未完成': 3}|0/3||
|172.67.206.179|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:3035::6815:4d67|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3035::6815:4d67|/|original|{'TLS未完成': 3}|0/3||
|60.254.170.127|/|omit|{'TLS未完成': 3}|0/3||
|60.254.170.127|/|original|{'TLS未完成': 3}|0/3||
|104.21.77.103|/|omit|{'TLS未完成': 3}|0/3||
|104.21.77.103|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### assets.help.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.167.212.60|/|omit|{'TLS未完成': 3}|0/3||
|3.167.212.60|/|original|{'TLS未完成': 3}|0/3||
|3.167.212.113|/|omit|{'TLS未完成': 3}|0/3||
|3.167.212.113|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### bits.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.222.244.39|/|omit|{'TLS未完成': 3}|0/3||
|52.222.244.39|/|original|{'TLS未完成': 3}|0/3||
|52.222.244.24|/|omit|{'TLS未完成': 3}|0/3||
|52.222.244.24|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:2363:1200:19:21d4:ac80:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2363:1200:19:21d4:ac80:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### blog.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|99.84.215.125|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.125|/|original|{'TLS未完成': 3}|0/3||
|99.84.215.98|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.98|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:2199:3600:2:b70:2c40:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2199:3600:2:b70:2c40:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### brand.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|13.249.182.119|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.119|/|original|{'TLS未完成': 3}|0/3||
|13.249.182.17|/|omit|{'TLS未完成': 3}|0/3||
|13.249.182.17|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:20ee:2000:0:79f:b600:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:20ee:2000:0:79f:b600:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### clips-media-assets2.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.164.154.43|/|omit|{'TLS未完成': 3}|0/3||
|18.164.154.43|/|original|{'TLS未完成': 3}|0/3||
|18.164.154.127|/|omit|{'TLS未完成': 3}|0/3||
|18.164.154.127|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### cn.nytimes.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.154.132.124|/|omit|{'TLS未完成': 3}|0/3||
|18.154.132.124|/|original|{'TLS未完成': 3}|0/3||
|18.154.132.67|/|omit|{'TLS未完成': 3}|0/3||
|18.154.132.67|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### comic.pixiv.net

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|210.140.131.153|/|omit|{'TCP未建立': 3}|0/3||
|210.140.131.153|/|original|{'TCP未建立': 3}|0/3||
|172.64.145.17|/|omit|{'TLS未完成': 3}|0/3||
|172.64.145.17|/|original|{'TLS未完成': 3}|0/3||
|104.18.42.239|/|omit|{'TLS未完成': 3}|0/3||
|104.18.42.239|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### costream.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### cvp.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|65.9.126.120|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.120|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:2048:5000:3:c1be:ad40:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2048:5000:3:c1be:ad40:93a1|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.64|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.64|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### deviantart.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.169.252.87|/|omit|{'TLS未完成': 3}|0/3||
|3.169.252.87|/|original|{'TLS未完成': 3}|0/3||
|3.169.252.89|/|omit|{'TLS未完成': 3}|0/3||
|3.169.252.89|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### discuss.dev.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.164.154.18|/|omit|{'TLS未完成': 3}|0/3||
|18.164.154.18|/|original|{'TLS未完成': 3}|0/3||
|18.164.154.129|/|omit|{'TLS未完成': 3}|0/3||
|18.164.154.129|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### dl.discordapp.net

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.18.48.115|/|omit|{'TLS未完成': 3}|0/3||
|104.18.48.115|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:3111::6812:3073|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3111::6812:3073|/|original|{'TLS未完成': 3}|0/3||
|104.18.52.172|/|omit|{'TLS未完成': 3}|0/3||
|104.18.52.172|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### extension-files.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.84.20.6|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.6|/|original|{'TLS未完成': 3}|0/3||
|52.84.20.49|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.49|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:203a:6200:2:5db4:1800:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:203a:6200:2:5db4:1800:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### extensions-discovery-images.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.84.20.8|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.8|/|original|{'TLS未完成': 3}|0/3||
|52.84.20.64|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.64|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### fandom.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.142.170|/|omit|{'TLS未完成': 3}|0/3||
|162.159.142.170|/|original|{'TLS未完成': 3}|0/3||
|172.66.2.166|/|omit|{'TLS未完成': 3}|0/3||
|172.66.2.166|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### help.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.21.40.243|/|omit|{'TLS未完成': 3}|0/3||
|104.21.40.243|/|original|{'TLS未完成': 3}|0/3||
|172.67.140.98|/|omit|{'TLS未完成': 3}|0/3||
|172.67.140.98|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:3031::ac43:8c62|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3031::ac43:8c62|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### hub.docker.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.64.144.69|/|omit|{'TLS未完成': 3}|0/3||
|172.64.144.69|/|original|{'TLS未完成': 3}|0/3||
|104.18.43.187|/|omit|{'TLS未完成': 3}|0/3||
|104.18.43.187|/|original|{'TLS未完成': 3}|0/3||
|2a06:98c1:3108::6812:2bbb|/|omit|{'TLS未完成': 3}|0/3||
|2a06:98c1:3108::6812:2bbb|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### id-cdn.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.169.231.19|/|omit|{'TLS未完成': 3}|0/3||
|3.169.231.19|/|original|{'TLS未完成': 3}|0/3||
|3.169.231.98|/|omit|{'TLS未完成': 3}|0/3||
|3.169.231.98|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### id.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|99.84.215.117|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.117|/|original|{'TLS未完成': 3}|0/3||
|99.84.215.90|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.90|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### kobo.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.18.37.155|/|omit|{'TLS未完成': 3}|0/3||
|104.18.37.155|/|original|{'TLS未完成': 3}|0/3||
|172.64.150.101|/|omit|{'TLS未完成': 3}|0/3||
|172.64.150.101|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### medium.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.152.4|/|omit|{'TLS未完成': 3}|0/3||
|162.159.152.4|/|original|{'TLS未完成': 3}|0/3||
|162.159.153.4|/|omit|{'TLS未完成': 3}|0/3||
|162.159.153.4|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:7::a29f:9904|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:7::a29f:9904|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### meetups.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|65.9.126.76|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.76|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.103|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.103|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:2048:6800:4:1d58:c100:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2048:6800:4:1d58:c100:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### mew.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.167.212.76|/|omit|{'TLS未完成': 3}|0/3||
|3.167.212.76|/|original|{'TLS未完成': 3}|0/3||
|3.167.212.47|/|omit|{'TLS未完成': 3}|0/3||
|3.167.212.47|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### mi.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|99.84.215.13|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.13|/|original|{'TLS未完成': 3}|0/3||
|99.84.215.78|/|omit|{'TLS未完成': 3}|0/3||
|99.84.215.78|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### mobile.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:9000:27e0:7000:a:3fb9:5140:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:27e0:7000:a:3fb9:5140:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.66|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.66|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.100|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.100|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### mod.io

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.18.35.127|/|omit|{'TLS未完成': 3}|0/3||
|104.18.35.127|/|original|{'TLS未完成': 3}|0/3||
|172.64.152.129|/|omit|{'TLS未完成': 3}|0/3||
|172.64.152.129|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:4407::6812:237f|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:4407::6812:237f|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### nicovideo.jp

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.164.174.25|/|omit|{'TLS未完成': 3}|0/3||
|18.164.174.25|/|original|{'TLS未完成': 3}|0/3||
|18.164.174.41|/|omit|{'TLS未完成': 3}|0/3||
|18.164.174.41|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### nyt.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.193.164|/|omit|{'TLS未完成': 3}|0/3||
|151.101.193.164|/|original|{'TLS未完成': 3}|0/3||
|151.101.129.164|/|omit|{'TLS未完成': 3}|0/3||
|151.101.129.164|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### nytimes.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.1.164|/|omit|{'TLS未完成': 3}|0/3||
|151.101.1.164|/|original|{'TLS未完成': 3}|0/3||
|151.101.129.164|/|omit|{'TLS未完成': 3}|0/3||
|151.101.129.164|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### panels.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.84.20.118|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.118|/|original|{'TLS未完成': 3}|0/3||
|52.84.20.56|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.56|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:203a:f000:5:99d3:8540:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:203a:f000:5:99d3:8540:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### passport.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|54.239.180.87|/|omit|{'TLS未完成': 3}|0/3||
|54.239.180.87|/|original|{'TLS未完成': 3}|0/3||
|54.239.180.36|/|omit|{'TLS未完成': 3}|0/3||
|54.239.180.36|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### player.m7g.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:9000:2048:4400:4:e437:a900:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2048:4400:4:e437:a900:93a1|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.44|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.44|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.36|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.36|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### pubsub-edge.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|65.9.126.86|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.86|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.36|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.36|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### quora.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.152.17|/|omit|{'TLS未完成': 3}|0/3||
|162.159.152.17|/|original|{'TLS未完成': 3}|0/3||
|162.159.153.247|/|omit|{'TLS未完成': 3}|0/3||
|162.159.153.247|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### rivals.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|99.84.41.54|/|omit|{'TLS未完成': 3}|0/3||
|99.84.41.54|/|original|{'TLS未完成': 3}|0/3||
|99.84.41.125|/|omit|{'TLS未完成': 3}|0/3||
|99.84.41.125|/|original|{'TLS未完成': 3}|0/3||
|2600:9000:2120:e800:c:e550:dd40:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:2120:e800:c:e550:dd40:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### safety.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|104.21.36.193|/|omit|{'TLS未完成': 3}|0/3||
|104.21.36.193|/|original|{'TLS未完成': 3}|0/3||
|2606:4700:3030::6815:24c1|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3030::6815:24c1|/|original|{'TLS未完成': 3}|0/3||
|172.67.198.195|/|omit|{'TLS未完成': 3}|0/3||
|172.67.198.195|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### sings.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:9000:27e0:d600:a:3fb9:5140:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:27e0:d600:a:3fb9:5140:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.48|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.48|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.69|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.69|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### source.pixiv.net

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|210.140.131.153|/|omit|{'TCP未建立': 3}|0/3||
|210.140.131.153|/|original|{'TCP未建立': 3}|0/3||
|172.64.145.17|/|omit|{'TLS未完成': 3}|0/3||
|172.64.145.17|/|original|{'TLS未完成': 3}|0/3||
|104.18.42.239|/|omit|{'TLS未完成': 3}|0/3||
|104.18.42.239|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### streamon.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### support-dev.discord.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|216.198.54.11|/|omit|{'TLS未完成': 3}|0/3||
|216.198.54.11|/|original|{'TLS未完成': 3}|0/3||
|216.198.53.11|/|omit|{'TLS未完成': 3}|0/3||
|216.198.53.11|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ttv-redirect.m7g.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2600:9000:27e0:4a00:a:3fb9:5140:93a1|/|omit|{'TLS未完成': 3}|0/3||
|2600:9000:27e0:4a00:a:3fb9:5140:93a1|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.100|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.100|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.69|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.69|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.107|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### vod-metro.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.154.132.18|/|omit|{'TLS未完成': 3}|0/3||
|18.154.132.18|/|original|{'TLS未完成': 3}|0/3||
|18.154.132.129|/|omit|{'TLS未完成': 3}|0/3||
|18.154.132.129|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### vod-secure.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|65.9.126.29|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.29|/|original|{'TLS未完成': 3}|0/3||
|65.9.126.64|/|omit|{'TLS未完成': 3}|0/3||
|65.9.126.64|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### vod-storyboards.twitch.tv

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|18.65.3.10|/|omit|{'TLS未完成': 3}|0/3||
|18.65.3.10|/|original|{'TLS未完成': 3}|0/3||
|18.65.3.12|/|omit|{'TLS未完成': 3}|0/3||
|18.65.3.12|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### wenxuecity.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|35.190.31.60|/|omit|{'TLS未完成': 3}|0/3||
|35.190.31.60|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### www.bbc.co.uk

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|212.58.233.252|/|omit|{'TCP未建立': 3}|0/3||
|212.58.233.252|/|original|{'TCP未建立': 3}|0/3||
|151.101.192.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.192.81|/|original|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### www.bbc.com

各次测试均没有HTTP状态，且本组TLS从未完成；记录了TCP/TLS超时、重置或握手alert。没有成功对照，无法区分网络阻断与服务端SNI限制。

当前分类：inconclusive。下一步：检查逐IP逐阶段错误，延长隔离冷却并验证其他可信地址；证书例外无法修复握手前重置/超时。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.64.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.64.81|/|original|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|omit|{'TLS未完成': 3}|0/3||
|151.101.128.81|/|original|{'TLS未完成': 2, 'TCP未建立': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

## 只得到HTTP错误响应：36个

### analytics.githubassets.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2606:50c0:8003::153|/|omit|{'HTTP404': 3}|0/3||
|2606:50c0:8003::153|/|original|{'HTTP404': 3}|0/3||
|185.199.111.153|/|omit|{'HTTP404': 3}|0/3||
|185.199.111.153|/|original|{'HTTP404': 3}|0/3||
|185.199.108.153|/|omit|{'HTTP404': 3}|0/3||
|185.199.108.153|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### api.dso.docker.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|34.107.240.12|/|omit|{'HTTP404': 3}|0/3||
|34.107.240.12|/|original|{'HTTP404': 3}|0/3||
|2600:1901:0:ad71::|/|omit|{'HTTP404': 3}|0/3||
|2600:1901:0:ad71::|/|original|{'HTTP404': 1, 'TLS未完成': 2}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### api1.origin.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.51.223.193|/|omit|{'HTTP404': 3}|0/3||
|23.51.223.193|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### assets.twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.194.214|/|omit|{'HTTP404': 3}|0/3||
|151.101.194.214|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.214|/|omit|{'HTTP404': 2, 'TLS未完成': 1}|0/3||
|151.101.2.214|/|original|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.25|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### bugs.discord.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.128.233|/|omit|{'HTTP530': 2, 'TLS未完成': 1}|0/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### camo.githubusercontent.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.109.133|/|omit|{'HTTP404': 3}|0/3||
|185.199.109.133|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|185.199.109.133|/|original|{'HTTP404': 3}|0/3||
|185.199.108.133|/|omit|{'HTTP404': 3}|0/3||
|185.199.108.133|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|185.199.108.133|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### canary-api.discordapp.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'TLS未完成': 2, 'HTTP530': 1}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### click.discord.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.138.232|/|omit|{'HTTP404': 2, 'TLS未完成': 1}|0/3||
|162.159.138.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### clientconfig.akamai.steamstatic.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|184.30.148.86|/|omit|{'HTTP404': 3}|0/3||
|184.30.148.86|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|184.30.148.86|/|original|{'HTTP404': 3}|0/3||
|184.30.148.68|/|omit|{'HTTP404': 3}|0/3||
|184.30.148.68|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|184.30.148.68|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### deviantart.net

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|32.185.91.72|/|omit|{'HTTP404': 3}|0/3||
|32.185.91.72|/|original|{'HTTP404': 3}|0/3||
|184.34.138.251|/|omit|{'HTTP404': 3}|0/3||
|184.34.138.251|/|original|{'HTTP404': 3}|0/3||
|3.167.192.50|/|omit|{'TLS未完成': 3}|0/3||
|3.167.192.50|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### dl.dropboxusercontent.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.125.2.15|/|omit|{'HTTP404': 3}|0/3||
|162.125.2.15|/|original|{'TLS未完成': 3}|0/3||
|2620:100:6017:15::a27d:20f|/|omit|{'HTTP404': 3}|0/3||
|2620:100:6017:15::a27d:20f|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### external-content.duckduckgo.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.250.30.213|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|52.250.30.213|/|omit|{'HTTP404': 3}|0/3||
|52.250.30.213|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### gateway.discord.gg

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.133.234|/|omit|{'HTTP404': 3}|0/3||
|162.159.133.234|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.234|/|omit|{'TLS未完成': 1, 'HTTP404': 2}|0/3||
|162.159.130.234|/|original|{'TLS未完成': 3}|0/3||
|162.159.136.234|/|omit|{'HTTP404': 3}|0/3||
|162.159.136.234|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ghcc.githubassets.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|185.199.111.153|/|omit|{'HTTP404': 3}|0/3||
|185.199.111.153|/|original|{'HTTP404': 3}|0/3||
|2606:50c0:8000::153|/|omit|{'HTTP404': 3}|0/3||
|2606:50c0:8000::153|/|original|{'HTTP404': 3}|0/3||
|185.199.108.153|/|omit|{'HTTP404': 3}|0/3||
|185.199.108.153|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### gql.twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.66.214|/|omit|{'HTTP400': 3}|0/3||
|151.101.66.214|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.214|/|omit|{'HTTP400': 2, 'TLS未完成': 1}|0/3||
|151.101.2.214|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### i18n.discordapp.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.130.233|/|omit|{'HTTP405': 2, 'TLS未完成': 1}|0/3||
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'TLS未完成': 2, 'HTTP405': 1}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### images-eds.xboxlive.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.45.173.156|/|omit|{'HTTP404': 3}|0/3||
|23.45.173.156|/|original|{'HTTP404': 3}|0/3||
|2600:1406:bc00:d::1742:35b|/|omit|{'HTTP404': 3}|0/3||
|2600:1406:bc00:d::1742:35b|/|original|{'HTTP404': 3}|0/3||
|23.45.173.138|/|omit|{'HTTP404': 3}|0/3||
|23.45.173.138|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### in.appcenter.ms

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|4.153.25.230|/|omit|{'HTTP404': 3}|0/3||
|4.153.25.230|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### irc-ws.chat.twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|35.82.110.254|/|omit|{'HTTP400': 3}|0/3||
|35.82.110.254|/|original|{'TLS未完成': 3}|0/3||
|35.166.17.117|/|omit|{'HTTP400': 3}|0/3||
|35.166.17.117|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### jsdelivr.pai233.top

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|66.33.60.34|/|omit|{'HTTP402': 3}|0/3||
|66.33.60.34|/|original|{'HTTP402': 3}|0/3||
|76.76.21.93|/|omit|{'HTTP402': 2, 'TCP未建立': 1}|0/3||
|76.76.21.93|/|original|{'HTTP402': 2, 'TCP未建立': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### objects-origin.githubusercontent.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.114.22|/|omit|{'HTTP405': 3}|0/3||
|140.82.114.22|/|replace:baidu.com|{'HTTP405': 3}|0/3||
|140.82.114.22|/|original|{'HTTP405': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### origin-a.akamaihd.net

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|96.7.181.7|/|omit|{'HTTP404': 3}|0/3||
|96.7.181.7|/|original|{'HTTP404': 3}|0/3||
|96.7.181.18|/|omit|{'HTTP404': 3}|0/3||
|96.7.181.18|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### safety.discord.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.128.233|/|omit|{'TLS未完成': 2, 'HTTP530': 1}|0/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### skyapi.onedrive.live.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|150.171.22.11|/|omit|{'HTTP400': 3}|0/3||
|150.171.22.11|/|replace:baidu.com|{'HTTP400': 3}|0/3||
|150.171.22.11|/|original|{'TLS未完成': 3}|0/3||
|2620:1ec:50::11|/|omit|{'HTTP400': 3}|0/3||
|2620:1ec:50::11|/|replace:baidu.com|{'HTTP400': 3}|0/3||
|2620:1ec:50::11|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### spade.twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|54.201.159.193|/|omit|{'HTTP400': 3}|0/3||
|54.201.159.193|/|original|{'TLS未完成': 3}|0/3||
|184.34.78.114|/|omit|{'HTTP400': 3}|0/3||
|184.34.78.114|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ssl.gstatic.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2001:4860:482b:7800::|/|omit|{'TLS未完成': 3, 'HTTP404': 3}|0/3||
|2001:4860:482b:7800::|/|replace:www.google.cn|{'HTTP404': 3}|0/3||
|2001:4860:482b:7800::|/|original|{'HTTP404': 3}|0/3||
|142.251.151.120|/|omit|{'TCP未建立': 3}|0/3||
|142.251.151.120|/|replace:www.google.cn|{'TCP未建立': 3}|0/3||
|142.251.151.120|/|original|{'TCP未建立': 3}|0/3||
|142.251.156.120|/|omit|{'TCP未建立': 3}|0/3||
|142.251.156.120|/|replace:www.google.cn|{'TCP未建立': 3}|0/3||
|142.251.156.120|/|original|{'TCP未建立': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### steam-chat.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.62.176.223|/|omit|{'HTTP404': 3}|0/3||
|23.62.176.223|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### steamuserimages-a.akamaihd.net

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.45.173.60|/|omit|{'HTTP404': 3}|0/3||
|23.45.173.60|/|original|{'HTTP404': 3}|0/3||
|23.45.173.71|/|omit|{'HTTP404': 3}|0/3||
|23.45.173.71|/|original|{'HTTP404': 3}|0/3||
|2600:1406:bc00:44::17d8:370d|/|omit|{'HTTP404': 3}|0/3||
|2600:1406:bc00:44::17d8:370d|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### storage.live.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|168.62.7.82|/|omit|{'HTTP400': 3}|0/3||
|168.62.7.82|/|original|{'HTTP400': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### store-images.s-microsoft.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.62.177.125|/|omit|{'HTTP404': 3}|0/3||
|23.62.177.125|/|original|{'HTTP404': 3}|0/3||
|2600:1406:5400:49f::3114|/|omit|{'HTTP404': 3}|0/3||
|2600:1406:5400:49f::3114|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### supervisor.ext-twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.84.20.18|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.18|/|original|{'HTTP404': 3}|0/3||
|52.84.20.112|/|omit|{'TLS未完成': 3}|0/3||
|52.84.20.112|/|original|{'HTTP404': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### trowel.twitch.tv

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|184.34.172.116|/|omit|{'HTTP400': 3}|0/3||
|184.34.172.116|/|original|{'TLS未完成': 3}|0/3||
|52.11.230.218|/|omit|{'HTTP400': 3}|0/3||
|52.11.230.218|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### url7195.discordapp.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'HTTP404': 1, 'TLS未完成': 2}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### url9177.discordapp.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.129.233|/|omit|{'TLS未完成': 2, 'HTTP404': 1}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'TLS未完成': 2, 'HTTP404': 1}|0/3||
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### url9624.discordapp.com

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.135.233|/|omit|{'HTTP404': 3}|0/3||
|162.159.135.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.130.233|/|omit|{'HTTP404': 2, 'TCP未建立': 1}|0/3||
|162.159.130.233|/|original|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|omit|{'TLS未完成': 3}|0/3||
|162.159.129.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### web-static.archive.org

拿到HTTP响应但状态均为4xx/5xx；根路径、请求方法、缺少资源ID或服务端限制均可能造成，不能单靠状态判封锁。

当前分类：inconclusive。下一步：依据该服务规则寻找有效公开路径与请求方法，再做原Host同IP对照。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|207.241.237.2|/|replace:baidu.com|{'HTTP404': 3}|0/3||
|207.241.237.2|/|omit|{'HTTP404': 3}|0/3||
|207.241.237.2|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

## HTTP200但原内容校验未通过：7个

### api.steampowered.com

原校验器错误地要求response/name字段，实际GetServerInfo返回servertime/servertimestring。公开API响应有效；但同一IP原始SNI只成功1或2轮，仍有连接不稳定。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.43.51.107|/ISteamWebAPIUtil/GetServerInfo/v1/|omit|{'TLS未完成': 3}|0/3||
|23.43.51.107|/ISteamWebAPIUtil/GetServerInfo/v1/|original|{'TLS完成但无HTTP': 1, 'HTTP200': 2}|0/3||
|23.43.51.103|/ISteamWebAPIUtil/GetServerInfo/v1/|omit|{'TLS未完成': 3}|0/3||
|23.43.51.103|/ISteamWebAPIUtil/GetServerInfo/v1/|original|{'TLS完成但无HTTP': 2, 'HTTP200': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### cn.vuejs.org

原校验器将vuejs作为标题匹配词，漏识别Vue.js。104.21.55.229原始SNI三轮证书验证通过且返回正确Vue中文首页，应更正为normal。

当前分类：normal。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|172.67.174.37|/|replace:vuejs.org|{'HTTP200': 2, 'TLS完成但无HTTP': 1}|0/3||
|172.67.174.37|/|omit|{'TLS未完成': 3}|0/3||
|172.67.174.37|/|original|{'HTTP200': 2, 'TLS未完成': 1}|0/3||
|104.21.55.229|/|replace:vuejs.org|{'HTTP200': 3}|0/3||
|104.21.55.229|/|omit|{'TLS未完成': 3}|0/3||
|104.21.55.229|/|original|{'HTTP200': 3}|0/3||
|2606:4700:3037::6815:37e5|/|replace:vuejs.org|{'TLS未完成': 1, 'HTTP200': 2}|0/3||
|2606:4700:3037::6815:37e5|/|omit|{'TLS未完成': 3}|0/3||
|2606:4700:3037::6815:37e5|/|original|{'HTTP200': 2, 'TLS未完成': 1}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### collector.github.com

原始SNI三轮证书通过、HTTP200，但根页面标题为空且只有图标。证明公开根页面可达，不证明遥测采集接口功能恢复；不应把它解释为封锁。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.112.21|/|replace:baidu.com|{'HTTP200': 3}|0/3||
|140.82.112.21|/|omit|{'HTTP200': 3}|0/3||
|140.82.112.21|/|original|{'HTTP200': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### dashboard.twitch.tv

原校验器只看首个标题Creator Dashboard，漏掉后续Twitch标题/元信息。返回Twitch页面壳，但各IP省略模式仅成功1或2轮，且未验证登录后的控制台功能。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.66.167|/|omit|{'TLS未完成': 2, 'HTTP200': 1}|0/3||
|151.101.66.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP200': 2, 'TLS未完成': 1}|0/3||
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### githubapp.com

原始SNI三轮证书通过、HTTP200，正文仅OK。健康检查可达，但没有实际业务资源证据，不应把它解释为封锁。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|140.82.113.30|/|omit|{'HTTP200': 3}|0/3||
|140.82.113.30|/|original|{'HTTP200': 3}|0/3||
|140.82.112.30|/|omit|{'HTTP200': 3}|0/3||
|140.82.112.30|/|original|{'HTTP200': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### i.epochtimes.com

省略SNI出现名称不匹配，继续读取得到HTTP200但采集正文为空；没有有效图片资源，不能证明忽略证书后目标内容恢复。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.45.173.143|/|omit|{'HTTP200': 3}|0/3||
|23.45.173.143|/|original|{'TLS未完成': 3}|0/3||
|23.45.173.135|/|omit|{'HTTP200': 3}|0/3||
|23.45.173.135|/|original|{'TLS未完成': 3}|0/3||
|151.139.128.13|/|omit|{'TCP未建立': 3}|0/3||
|151.139.128.13|/|original|{'TCP未建立': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### ingest.twitch.tv

省略SNI出现名称不匹配，继续读取只有OK健康检查。未测试推流协议/推流功能，不能将健康检查当作推流恢复。

当前分类：inconclusive。下一步：修正已确认的内容校验遗漏；为服务选真实公开资源，不能将OK或空正文算完整业务恢复。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|52.41.12.122|/|omit|{'HTTP200': 3}|0/3||
|52.41.12.122|/|original|{'TLS未完成': 3}|0/3||
|18.236.30.8|/|omit|{'HTTP200': 3}|0/3||
|18.236.30.8|/|original|{'TLS未完成': 3}|0/3||
|2600:1f14:3d1f:f01:542a:b4e8:97f2:2e10|/|omit|{'HTTP200': 3}|0/3||
|2600:1f14:3d1f:f01:542a:b4e8:97f2:2e10|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

## 有成功但稳定性或SNI归因条件不足：10个

### clips.twitch.tv

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.66.167|/|omit|{'HTTP200': 2, 'TLS未完成': 1}|2/3||
|151.101.66.167|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.167|/|omit|{'HTTP200': 1, 'TLS未完成': 2}|1/3||
|151.101.2.167|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### discord.com

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|162.159.138.232|/|omit|{'HTTP200': 2, 'TLS未完成': 1}|2/3||
|162.159.138.232|/|original|{'TLS未完成': 3}|0/3||
|162.159.128.233|/|omit|{'HTTP200': 1, 'TLS未完成': 2}|1/3||
|162.159.128.233|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### disqus.com

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.128.134|/|omit|{'HTTP200': 3}|2/3||
|151.101.128.134|/|original|{'TLS未完成': 3}|0/3||
|151.101.192.134|/|omit|{'HTTP200': 3}|2/3||
|151.101.192.134|/|original|{'TLS未完成': 3}|0/3||
|151.101.64.134|/|omit|{'HTTP200': 3}|2/3||
|151.101.64.134|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### en.wikipedia.org

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'TCP未建立': 2, 'TLS未完成': 1}|0/3||
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|omit|{'HTTP200': 1, 'TCP未建立': 1, 'TLS完成但无HTTP': 1}|1/3||
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|original|{'TLS未完成': 1, 'TCP未建立': 2}|0/3||
|208.80.153.224|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'TCP未建立': 2, 'HTTP200': 1}|1/3||
|208.80.153.224|/static/favicon/wikipedia.ico|omit|{'TLS未完成': 1, 'HTTP200': 1, 'TCP未建立': 1}|1/3||
|208.80.153.224|/static/favicon/wikipedia.ico|original|{'TLS未完成': 1, 'TCP未建立': 2}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### github.com

同IP原始、省略、替换均2/3标准HTTPS成功，原始模式另一次TCP超时；不能将通用连接不稳定归因于SNI。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|20.172.24.160|/|replace:baidu.com|{'HTTP200': 2, 'TCP未建立': 1}|2/3||
|20.172.24.160|/|omit|{'HTTP200': 2, 'TCP未建立': 1}|2/3||
|20.172.24.160|/|original|{'HTTP200': 2, 'TCP未建立': 1}|2/3||

完整错误原文与逐次证据行号见同名JSON。

### maps.wikimedia.org

存在HTTP429限流；原始SNI也成功过，且规则IP握手超时。未获得三轮稳定可用结果，不能只看偶发成功。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::2:b|/|replace:mediawiki.org|{'HTTP200': 1, 'HTTP429': 2}|1/3||
|2620:0:863:ed1a::2:b|/|omit|{'HTTP429': 3}|0/3||
|2620:0:863:ed1a::2:b|/|original|{'HTTP429': 3}|0/3||
|208.80.153.240|/|replace:mediawiki.org|{'HTTP200': 1, 'HTTP429': 2}|1/3||
|208.80.153.240|/|omit|{'HTTP200': 1, 'HTTP429': 2}|1/3||
|208.80.153.240|/|original|{'HTTP200': 1, 'HTTP429': 2}|1/3||
|198.35.26.240|/|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.240|/|omit|{'TLS未完成': 3}|0/3||
|198.35.26.240|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### store.steampowered.com

省略和替换在同IP均3/3标准HTTPS成功；原始SNI2/3成功，另一次TLS已完成后读取超时。因此可说明省略/替换能用，不能归因为必须绕过SNI干扰。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|23.62.178.111|/about/|omit|{'HTTP200': 3}|3/3||
|23.62.178.111|/about/|replace:baidu.com|{'HTTP200': 3}|3/3||
|23.62.178.111|/about/|original|{'HTTP200': 2, 'TLS完成但无HTTP': 1}|2/3||

完整错误原文与逐次证据行号见同名JSON。

### www.dropbox.com

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:100:6017:18::a27d:212|/|replace:baidu.com|{'HTTP200': 3}|2/3||
|2620:100:6017:18::a27d:212|/|omit|{'HTTP200': 3}|2/3||
|2620:100:6017:18::a27d:212|/|original|{'TLS未完成': 3}|0/3||
|162.125.69.1|/|replace:baidu.com|{'TCP未建立': 3}|0/3||
|162.125.69.1|/|omit|{'TCP未建立': 3}|0/3||
|162.125.69.1|/|original|{'TCP未建立': 3}|0/3||
|162.125.2.18|/|replace:baidu.com|{'HTTP200': 3}|2/3||
|162.125.2.18|/|omit|{'HTTP200': 3}|2/3||
|162.125.2.18|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### www.twitch.tv

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|151.101.194.214|/|omit|{'HTTP200': 1, 'TLS未完成': 2}|1/3||
|151.101.194.214|/|original|{'TLS未完成': 3}|0/3||
|151.101.2.214|/|omit|{'TLS未完成': 2, 'HTTP200': 1}|1/3||
|151.101.2.214|/|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

### zh.wikipedia.org

至少一次目标内容验证成功，但未达到同IP同模式三轮成功，或原始SNI也能成功，不能认定需要SNI绕过。

当前分类：inconclusive。下一步：按同IP隔离复测，分别评估应用可用与SNI差异，避免共享IP残留影响。

|IP|路径|模式|各阶段/HTTP次数|原分析标准成功/尝试|重定向Location|
|---|---|---|---|---|---|
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'HTTP200': 1, 'TCP未建立': 1, 'TLS完成但无HTTP': 1}|1/3||
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|omit|{'HTTP200': 1, 'TCP未建立': 2}|1/3||
|2620:0:863:ed1a::1|/static/favicon/wikipedia.ico|original|{'TLS未完成': 3}|0/3||
|208.80.153.224|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'TCP未建立': 1, 'HTTP200': 2}|2/3||
|208.80.153.224|/static/favicon/wikipedia.ico|omit|{'TCP未建立': 2, 'HTTP200': 1}|1/3||
|208.80.153.224|/static/favicon/wikipedia.ico|original|{'TCP未建立': 1, 'TLS未完成': 2}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|replace:mediawiki.org|{'TLS未完成': 3}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|omit|{'TLS未完成': 3}|0/3||
|198.35.26.224|/static/favicon/wikipedia.ico|original|{'TLS未完成': 3}|0/3||

完整错误原文与逐次证据行号见同名JSON。

