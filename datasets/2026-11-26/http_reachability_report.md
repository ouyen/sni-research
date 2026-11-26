# 按任意HTTP响应判断SNI绕过效果

按用户新标准复核已有日志：100–599有效HTTP状态均算连接通过，包括3xx/4xx/5xx。原始Host、路径、IP不变。仍区分严格证书成功与诊断绕过。没有新增网络请求。

确认条件：同一IP/路径至少3个对应轮次原始SNI在TCP建立后TLS失败，而省略/替换取得HTTP响应；该组原始模式没有任何TLS完成/HTTP成功记录。单纯TCP失败不归因SNI。证据仅支持SNI敏感差异/疑似干扰，不证明网络封锁归因。

直接候选还要求所测原生DoH地址都验证了省略，且所有所测原生地址原始SNI均未收到HTTP。规则IP/部分IP成功及原始SNI在其他IP可用的项单列。

## 统计

{
  "omit_sni": 71,
  "original_http_reachable": 122,
  "intermittent_or_insufficient_control": 38,
  "no_verified_bypass": 65,
  "both": 21,
  "no_public_endpoint": 12,
  "replace_sni": 2
}

## 直接省略，证书通过（38）

- `amazon.co.jp`
- `apkmirror.com`
- `artstation.com`
- `dev.twitch.tv`
- `disqus.com`
- `dl.dropboxusercontent.com`
- `docker.io`
- `dropbox.com`
- `duckduckgo.com`
- `e-hentai.org`
- `epochtimes.com`
- `euronews.com`
- `external-content.duckduckgo.com`
- `forum.f-droid.org`
- `gateway.discord.gg`
- `gravatar.com`
- `i.imgur.com`
- `i.pximg.net`
- `imgur.com`
- `inspector.twitch.tv`
- `media.discordapp.net`
- `mega.nz`
- `pinterest.com`
- `pixiv.net`
- `printer.discordapp.com`
- `ptb.discord.com`
- `qa.nicovideo.jp`
- `spade.twitch.tv`
- `startpage.com`
- `steamcommunity.com`
- `thetvdb.com`
- `trowel.twitch.tv`
- `update.greasyfork.org`
- `uptodown.com`
- `vimeo.com`
- `web-static.archive.org`
- `www.dropbox.com`
- `www.steamcommunity.com`

## 直接省略，另需证书例外（18）

- `1lib.sk`
- `bandcamp.com`
- `cdn.steamcommunity.com`
- `donate.epochtimes.com`
- `gist.github.com`
- `i.epochtimes.com`
- `ingest.twitch.tv`
- `irc-ws.chat.twitch.tv`
- `link.twitch.tv`
- `mastodon.social`
- `mega.io`
- `ms-sso.copilot.microsoft.com`
- `nyaa.si`
- `onedrive.live.com`
- `scratch.mit.edu`
- `singlelogin.re`
- `skyapi.onedrive.live.com`
- `vercel.app`

## 有IP条件或原始模式其他地址可用（38）

- `app-api.pixiv.net`
- `app.twitch.tv`
- `assets.twitch.tv`
- `bbc.com`
- `canary.discord.com`
- `cdn-canary.discordapp.com`
- `cdn.discordapp.com`
- `dic.pixiv.net`
- `discord.gg`
- `discordapp.com`
- `embed.pixiv.net`
- `engineering.pixiv.net`
- `exhentai.org`
- `factory.pixiv.net`
- `gn-web-assets.api.bbc.com`
- `gql.twitch.tv`
- `greasyfork.org`
- `i.stack.imgur.com`
- `images-ext-1.discordapp.net`
- `images-ext-2.discordapp.net`
- `imp.pixiv.net`
- `instagram.com`
- `link.pixiv.net`
- `m.twitch.tv`
- `market.pixiv.net`
- `oauth.secure.pixiv.net`
- `pax.discord.com`
- `player.twitch.tv`
- `ptb.discordapp.com`
- `reddit.com`
- `redditmedia.com`
- `sketch.pixiv.net`
- `support.discord.com`
- `twitch.tv`
- `url9624.discordapp.com`
- `v2ex.com`
- `www.pixiv.net`
- `www.quora.com`

## 实测仅替换有效（2）

- `gn-web-assets.api.bbc.com`
- `www.quora.com`

## 全331项

|主机|连接标准分类|原始模式曾收到HTTP|已确认方式、IP和HTTP状态|
|---|---|---|---|
|1lib.sk|omit_sni|False|omit (无SNI) @ 216.146.31.1 HTTP 307|
|a.pixiv.org|original_http_reachable|True||
|accounts.pixiv.net|intermittent_or_insufficient_control|False||
|adserver.wenxuecity.com|no_verified_bypass|False||
|aem.dropbox.com|no_verified_bypass|False||
|affiliate.twitch.tv|no_verified_bypass|False||
|ajax.googleapis.com|no_verified_bypass|False||
|amazon.co.jp|omit_sni|False|omit (无SNI) @ 18.246.95.183 HTTP 301; omit (无SNI) @ 18.246.98.187 HTTP 301|
|analytics.githubassets.com|original_http_reachable|True||
|api.dso.docker.com|original_http_reachable|True||
|api.fanbox.cc|original_http_reachable|True||
|api.github.com|original_http_reachable|True||
|api.steampowered.com|original_http_reachable|True||
|api.twitch.tv|no_verified_bypass|False||
|api1.origin.com|original_http_reachable|True||
|apkmirror.com|both|False|omit (无SNI) @ 104.17.66.215 HTTP 301; replace none @ 104.17.66.215 HTTP 403; omit (无SNI) @ 104.17.65.215 HTTP 301; replace none @ 104.17.65.215 HTTP 403; omit (无SNI) @ 2606:4700::6811:45d7 HTTP 301; replace none @ 2606:4700::6811:45d7 HTTP 403|
|app-api.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.158 HTTP 403|
|app.twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.2.167 HTTP 302|
|appcenter.ms|original_http_reachable|True||
|appledaily.com|no_verified_bypass|False||
|apps.discordapp.com|intermittent_or_insufficient_control|False||
|archive.org|no_verified_bypass|False||
|archiveprogram.github.com|original_http_reachable|True||
|arkoselabs.com|original_http_reachable|True||
|artstation.com|omit_sni|False|omit (无SNI) @ 104.19.169.40 HTTP 403; omit (无SNI) @ 104.19.170.40 HTTP 403|
|assets-cdn.github.com|no_public_endpoint|False||
|assets.help.twitch.tv|no_verified_bypass|False||
|assets.twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.194.214 HTTP 404|
|avatars.akamai.steamstatic.com|original_http_reachable|True||
|avatars.fastly.steamstatic.com|original_http_reachable|True||
|avatars.githubusercontent.com|original_http_reachable|True||
|avatars.steamstatic.com|original_http_reachable|True||
|avatars0.githubusercontent.com|original_http_reachable|True||
|avatars1.githubusercontent.com|original_http_reachable|True||
|avatars2.githubusercontent.com|original_http_reachable|True||
|avatars3.githubusercontent.com|original_http_reachable|True||
|badges.twitch.tv|no_public_endpoint|False||
|bandcamp.com|omit_sni|False|omit (无SNI) @ 151.101.193.91 HTTP 200; omit (无SNI) @ 151.101.65.91 HTTP 200|
|bbc.com|omit_sni|False|omit (无SNI) @ 2a04:4e42:200::81 HTTP 301|
|bits.twitch.tv|no_verified_bypass|False||
|blog.discord.com|intermittent_or_insufficient_control|False||
|blog.twitch.tv|no_verified_bypass|False||
|brand.twitch.tv|no_verified_bypass|False||
|bugs.discord.com|intermittent_or_insufficient_control|False||
|camo.githubusercontent.com|original_http_reachable|True||
|canary-api.discordapp.com|intermittent_or_insufficient_control|False||
|canary.discord.com|omit_sni|False|omit (无SNI) @ 162.159.138.232 HTTP 200|
|canary.discordapp.com|intermittent_or_insufficient_control|False||
|cdn-canary.discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.133.233 HTTP 403|
|cdn-ptb.discordapp.com|intermittent_or_insufficient_control|False||
|cdn.akamai.steamstatic.com|original_http_reachable|True||
|cdn.discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.135.233 HTTP 403|
|cdn.jsdelivr.net|original_http_reachable|True||
|cdn.steamcommunity.com|both|False|replace baidu.com @ 184.28.81.137 HTTP 200; omit (无SNI) @ 184.28.81.137 HTTP 200; replace baidu.com @ 184.28.81.147 HTTP 200; omit (无SNI) @ 184.28.81.147 HTTP 200|
|central.github.com|original_http_reachable|True||
|challenges.cloudflare.com|original_http_reachable|True||
|checkout.steampowered.com|original_http_reachable|True||
|classroom.github.com|original_http_reachable|True||
|click.discord.com|intermittent_or_insufficient_control|False||
|clientconfig.akamai.steamstatic.com|original_http_reachable|True||
|clips-media-assets2.twitch.tv|no_verified_bypass|False||
|clips.twitch.tv|intermittent_or_insufficient_control|False||
|cloud.githubusercontent.com|original_http_reachable|True||
|cn.nytimes.com|no_verified_bypass|False||
|cn.vuejs.org|original_http_reachable|True||
|codeload.github.com|original_http_reachable|True||
|collector.github.com|original_http_reachable|True||
|comic.pixiv.net|no_verified_bypass|False||
|community.akamai.steamstatic.com|original_http_reachable|True||
|community.cloudflare.steamstatic.com|original_http_reachable|True||
|community.steamstatic.com|original_http_reachable|True||
|costream.twitch.tv|no_verified_bypass|False||
|count.wenxuecity.com|no_verified_bypass|False||
|countess.twitch.tv|no_public_endpoint|False||
|cvp.twitch.tv|no_verified_bypass|False||
|dashboard.twitch.tv|intermittent_or_insufficient_control|False||
|desktop.docker.com|original_http_reachable|True||
|desktop.github.com|original_http_reachable|True||
|desktop.githubusercontent.com|original_http_reachable|True||
|dev.twitch.tv|omit_sni|False|omit (无SNI) @ 18.154.143.58 HTTP 200|
|developer.github.com|original_http_reachable|True||
|deviantart.com|no_verified_bypass|False||
|deviantart.net|original_http_reachable|True||
|dic.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.155 HTTP 403|
|discord.com|intermittent_or_insufficient_control|False||
|discord.gg|omit_sni|False|omit (无SNI) @ 162.159.136.234 HTTP 301|
|discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.134.233 HTTP 301|
|discordcdn.com|original_http_reachable|True||
|discuss.dev.twitch.tv|no_verified_bypass|False||
|disqus.com|omit_sni|False|omit (无SNI) @ 151.101.128.134 HTTP 200; omit (无SNI) @ 151.101.192.134 HTTP 200; omit (无SNI) @ 151.101.64.134 HTTP 200|
|dl.discordapp.net|no_verified_bypass|False||
|dl.dropboxusercontent.com|omit_sni|False|omit (无SNI) @ 162.125.2.15 HTTP 404; omit (无SNI) @ 2620:100:6017:15::a27d:20f HTTP 404|
|docker.io|both|False|omit (无SNI) @ 184.196.61.15 HTTP 302; replace baidu.com @ 184.196.61.15 HTTP 302; omit (无SNI) @ 34.235.79.118 HTTP 302; replace baidu.com @ 34.235.79.118 HTTP 302; omit (无SNI) @ 2600:1f18:2148:bc00:3c5a:6582:ebd6:8e5b HTTP 302; replace baidu.com @ 2600:1f18:2148:bc00:3c5a:6582:ebd6:8e5b HTTP 302|
|docs.docker.com|original_http_reachable|True||
|docs.github.com|original_http_reachable|True||
|donate.epochtimes.com|omit_sni|False|omit (无SNI) @ 34.110.146.84 HTTP 200|
|dot.sb|no_verified_bypass|False||
|downloads.openwrt.org|original_http_reachable|True||
|dropbox-dns.com|no_public_endpoint|False||
|dropbox.com|both|False|replace baidu.com @ 162.125.248.18 HTTP 301; omit (无SNI) @ 162.125.248.18 HTTP 301; replace baidu.com @ 2620:100:6040:18::a27d:f812 HTTP 301; omit (无SNI) @ 2620:100:6040:18::a27d:f812 HTTP 301|
|dropboxapi.com|original_http_reachable|True||
|duckduckgo.com|both|False|replace baidu.com @ 52.250.42.157 HTTP 200; omit (无SNI) @ 52.250.42.157 HTTP 200|
|dw.com|no_verified_bypass|False||
|e-hentai.org|omit_sni|False|omit (无SNI) @ 172.66.132.196 HTTP 200; omit (无SNI) @ 172.66.140.62 HTTP 200|
|education.github.com|original_http_reachable|True||
|embed.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.161 HTTP 403|
|en-dic.pixiv.net|intermittent_or_insufficient_control|False||
|en.wikipedia.org|intermittent_or_insufficient_control|False||
|engineering.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.158 HTTP 421|
|enterprise.github.com|original_http_reachable|True||
|epochtimes.com|omit_sni|False|omit (无SNI) @ 130.211.7.151 HTTP 301|
|euronews.com|omit_sni|False|omit (无SNI) @ 54.220.37.151 HTTP 301; omit (无SNI) @ 54.194.101.53 HTTP 301|
|exhentai.org|omit_sni|False|omit (无SNI) @ 178.175.128.252 HTTP 302|
|extension-files.twitch.tv|no_verified_bypass|False||
|extensions-discovery-images.twitch.tv|no_verified_bypass|False||
|external-content.duckduckgo.com|both|False|replace baidu.com @ 52.250.30.213 HTTP 404; omit (无SNI) @ 52.250.30.213 HTTP 404|
|factory.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.161 HTTP 403|
|fanatical.imgix.net|original_http_reachable|True||
|fanbox.cc|original_http_reachable|True||
|fandom.com|no_verified_bypass|False||
|fastly.jsdelivr.net|original_http_reachable|True||
|fdroid.org|original_http_reachable|True||
|feedback.discord.com|intermittent_or_insufficient_control|False||
|files.nexus-cdn.com|original_http_reachable|True||
|fonts.googleapis.com|no_verified_bypass|False||
|fonts.gstatic.com|no_verified_bypass|False||
|forum.f-droid.org|both|False|omit (无SNI) @ 37.218.242.53 HTTP 200; replace baidu.com @ 37.218.242.53 HTTP 200; omit (无SNI) @ 2a00:c6c0:0:151:3::53 HTTP 200; replace baidu.com @ 2a00:c6c0:0:151:3::53 HTTP 200|
|g.static.mega.co.nz|original_http_reachable|True||
|gateway.discord.gg|omit_sni|False|omit (无SNI) @ 162.159.133.234 HTTP 404; omit (无SNI) @ 162.159.136.234 HTTP 404|
|gds-vhs-drops-campaign-images.twitch.tv|no_public_endpoint|False||
|ghcc.githubassets.com|original_http_reachable|True||
|gist.github.com|both|False|omit (无SNI) @ 20.169.109.160 HTTP 200; replace baidu.com @ 20.169.109.160 HTTP 200; omit (无SNI) @ 172.182.252.133 HTTP 200; replace baidu.com @ 172.182.252.133 HTTP 200|
|github-releases.githubusercontent.com|original_http_reachable|True||
|github.com|original_http_reachable|True||
|github.dev|original_http_reachable|True||
|github.githubassets.com|original_http_reachable|True||
|github.io|original_http_reachable|True||
|githubapp.com|original_http_reachable|True||
|githubstatus.com|original_http_reachable|True||
|githubusercontent.com|no_public_endpoint|False||
|gn-web-assets.api.bbc.com|replace_sni|False|replace static-web-assets.gnl-common.bbcverticals.com @ 13.249.126.107 HTTP 403; replace static-web-assets.gnl-common.bbcverticals.com @ 13.249.126.119 HTTP 403|
|goods.pixiv.net|intermittent_or_insufficient_control|False||
|google.com|no_verified_bypass|False||
|gql.twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.66.214 HTTP 400|
|gravatar.com|omit_sni|False|omit (无SNI) @ 192.0.80.242 HTTP 200; omit (无SNI) @ 192.0.80.239 HTTP 200|
|greasyfork.org|omit_sni|False|omit (无SNI) @ 50.116.4.196 HTTP 403|
|guides.github.com|original_http_reachable|True||
|hb.imgix.net|original_http_reachable|True||
|hcaptcha.com|original_http_reachable|True||
|help.github.com|original_http_reachable|True||
|help.steampowered.com|original_http_reachable|True||
|help.twitch.tv|no_verified_bypass|False||
|hub.docker.com|no_verified_bypass|False||
|i.epochtimes.com|omit_sni|False|omit (无SNI) @ 23.45.173.143 HTTP 200; omit (无SNI) @ 23.45.173.135 HTTP 200|
|i.imgur.com|omit_sni|False|omit (无SNI) @ 199.232.192.193 HTTP 302; omit (无SNI) @ 199.232.196.193 HTTP 302; omit (无SNI) @ 151.101.196.193 HTTP 302|
|i.pximg.net|both|False|replace baidu.com @ 210.140.139.134 HTTP 200; omit (无SNI) @ 210.140.139.134 HTTP 200; replace baidu.com @ 210.140.139.138 HTTP 200; omit (无SNI) @ 210.140.139.138 HTTP 200; replace baidu.com @ 210.140.139.150 HTTP 200; omit (无SNI) @ 210.140.139.150 HTTP 200|
|i.stack.imgur.com|omit_sni|False|omit (无SNI) @ 151.101.196.193 HTTP 301|
|i.ytimg.com|no_verified_bypass|False||
|i18n.discord.com|intermittent_or_insufficient_control|False||
|i18n.discordapp.com|intermittent_or_insufficient_control|False||
|id-cdn.twitch.tv|no_verified_bypass|False||
|id.twitch.tv|no_verified_bypass|False||
|images-eds.xboxlive.com|original_http_reachable|True||
|images-ext-1.discordapp.net|omit_sni|False|omit (无SNI) @ 162.159.133.232 HTTP 403|
|images-ext-2.discordapp.net|omit_sni|False|omit (无SNI) @ 162.159.129.232 HTTP 403|
|img.shields.io|original_http_reachable|True||
|imgur.com|omit_sni|False|omit (无SNI) @ 199.232.196.193 HTTP 200; omit (无SNI) @ 199.232.192.193 HTTP 200|
|imp.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.155 HTTP 403|
|in.appcenter.ms|original_http_reachable|True||
|ingest.twitch.tv|omit_sni|False|omit (无SNI) @ 52.41.12.122 HTTP 200; omit (无SNI) @ 18.236.30.8 HTTP 200; omit (无SNI) @ 2600:1f14:3d1f:f01:542a:b4e8:97f2:2e10 HTTP 200|
|inspector.twitch.tv|omit_sni|False|omit (无SNI) @ 44.227.181.161 HTTP 200; omit (无SNI) @ 54.186.213.251 HTTP 200|
|instagram.com|omit_sni|False|omit (无SNI) @ 2a03:2880:f20d:1e5:face:b00c:0:4420 HTTP 301|
|irc-ws-r.chat.twitch.tv|no_public_endpoint|False||
|irc-ws.chat.twitch.tv|omit_sni|False|omit (无SNI) @ 35.82.110.254 HTTP 400; omit (无SNI) @ 35.166.17.117 HTTP 400|
|jsd.proxy.aks.moe|original_http_reachable|True||
|jsdelivr.pai233.top|original_http_reachable|True||
|kobo.com|no_verified_bypass|False||
|lab.github.com|no_public_endpoint|False||
|link.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.158 HTTP 403|
|link.twitch.tv|omit_sni|False|omit (无SNI) @ 67.199.248.12 HTTP 301; omit (无SNI) @ 67.199.248.13 HTTP 301|
|login.docker.com|original_http_reachable|True||
|login.steampowered.com|original_http_reachable|True||
|m.twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.130.214 HTTP 200|
|maps.wikimedia.org|original_http_reachable|True||
|market.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.161 HTTP 421|
|mastodon.social|omit_sni|False|omit (无SNI) @ 151.101.65.55 HTTP 200; omit (无SNI) @ 151.101.129.55 HTTP 200; omit (无SNI) @ 2a04:4e42::311 HTTP 200|
|maxcdn.bootstrapcdn.com|original_http_reachable|True||
|media.discordapp.net|omit_sni|False|omit (无SNI) @ 162.159.128.232 HTTP 403; omit (无SNI) @ 162.159.130.232 HTTP 403|
|media.steampowered.com|original_http_reachable|True||
|mediawiki.org|original_http_reachable|True||
|medium.com|no_verified_bypass|False||
|meetups.twitch.tv|no_verified_bypass|False||
|mega.co.nz|original_http_reachable|True||
|mega.io|omit_sni|False|omit (无SNI) @ 94.24.37.162 HTTP 200; omit (无SNI) @ 66.203.127.23 HTTP 200; omit (无SNI) @ 2001:678:25c:2215::552 HTTP 200|
|mega.nz|omit_sni|False|omit (无SNI) @ 31.216.145.5 HTTP 200; omit (无SNI) @ 31.216.144.5 HTTP 200; omit (无SNI) @ 2a0b:e46:1:145::5 HTTP 200|
|merch.discordapp.com|intermittent_or_insufficient_control|False||
|mew.twitch.tv|no_verified_bypass|False||
|mi.twitch.tv|no_verified_bypass|False||
|mobile.twitch.tv|no_verified_bypass|False||
|mod.io|no_verified_bypass|False||
|ms-sso.copilot.microsoft.com|both|False|omit (无SNI) @ 20.190.190.195 HTTP 302; replace microsoft.com @ 20.190.190.195 HTTP 302; omit (无SNI) @ 20.190.190.196 HTTP 302; replace microsoft.com @ 20.190.190.196 HTTP 302; omit (无SNI) @ 2603:1037:1:128::9 HTTP 302; replace microsoft.com @ 2603:1037:1:128::9 HTTP 302|
|music.twitch.tv|intermittent_or_insufficient_control|False||
|nexusmods.com|original_http_reachable|True||
|nicovideo.jp|no_verified_bypass|False||
|nyaa.si|both|False|replace ddos-guard.net @ 186.2.163.20 HTTP 200; omit (无SNI) @ 186.2.163.20 HTTP 200|
|nyt.com|no_verified_bypass|False||
|nytimes.com|no_verified_bypass|False||
|oauth.secure.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.155 HTTP 403|
|objects-origin.githubusercontent.com|original_http_reachable|True||
|onedrive.live|no_public_endpoint|False||
|onedrive.live.com|both|False|omit (无SNI) @ 13.107.137.11 HTTP 302; replace baidu.com @ 13.107.137.11 HTTP 302; omit (无SNI) @ 13.107.139.11 HTTP 302; replace baidu.com @ 13.107.139.11 HTTP 302|
|opengraph.githubassets.com|original_http_reachable|True||
|origin-a.akamaihd.net|original_http_reachable|True||
|packages.elastic.co|original_http_reachable|True||
|pages.github.com|original_http_reachable|True||
|panels.twitch.tv|no_verified_bypass|False||
|partner.github.com|original_http_reachable|True||
|passport.twitch.tv|no_verified_bypass|False||
|pax.discord.com|omit_sni|False|omit (无SNI) @ 162.159.135.232 HTTP 302|
|pax.discordapp.com|intermittent_or_insufficient_control|False||
|phncdn.com|no_public_endpoint|False||
|pinimg.com|original_http_reachable|True||
|pinterest.com|omit_sni|False|omit (无SNI) @ 151.101.128.84 HTTP 308; omit (无SNI) @ 151.101.0.84 HTTP 308|
|pinterest.info|original_http_reachable|True||
|pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.158 HTTP 301; omit (无SNI) @ 210.140.139.155 HTTP 301|
|player.m7g.twitch.tv|no_verified_bypass|False||
|player.twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.194.167 HTTP 302|
|ppa.launchpad.net|original_http_reachable|True||
|premium-files.nexus-cdn.com|original_http_reachable|True||
|printer.discord.com|intermittent_or_insufficient_control|False||
|printer.discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.129.233 HTTP 302; omit (无SNI) @ 162.159.130.233 HTTP 302|
|ptb.discord.com|omit_sni|False|omit (无SNI) @ 162.159.137.232 HTTP 200; omit (无SNI) @ 162.159.138.232 HTTP 200|
|ptb.discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.129.233 HTTP 301|
|pubsub-edge.twitch.tv|no_verified_bypass|False||
|qa.nicovideo.jp|omit_sni|False|omit (无SNI) @ 124.146.170.109 HTTP 302|
|quora.com|no_verified_bypass|False||
|raw.github.com|original_http_reachable|True||
|raw.githubusercontent.com|original_http_reachable|True||
|raw.incept.pw|original_http_reachable|True||
|redd.it|intermittent_or_insufficient_control|False||
|reddit.com|both|False|omit (无SNI) @ 2a04:4e42:200::396 HTTP 301; replace baidu.com @ 2a04:4e42:200::396 HTTP 301|
|redditmedia.com|both|False|replace baidu.com @ 2a04:4e42:600::396 HTTP 301; omit (无SNI) @ 2a04:4e42:600::396 HTTP 301|
|registry.npmjs.org|original_http_reachable|True||
|repo1.maven.org|original_http_reachable|True||
|resources.github.com|original_http_reachable|True||
|rivals.twitch.tv|no_verified_bypass|False||
|safety.discord.com|intermittent_or_insufficient_control|False||
|safety.twitch.tv|no_verified_bypass|False||
|scholar.googleusercontent.com|no_verified_bypass|False||
|scratch.mit.edu|omit_sni|False|omit (无SNI) @ 151.101.194.133 HTTP 200; omit (无SNI) @ 151.101.2.133 HTTP 200|
|sensei.pixiv.net|intermittent_or_insufficient_control|False||
|services.github.com|original_http_reachable|True||
|singlelogin.re|omit_sni|False|omit (无SNI) @ 176.123.7.105 HTTP 503; omit (无SNI) @ 103.224.182.238 HTTP 302|
|sings.twitch.tv|no_verified_bypass|False||
|sketch.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.161 HTTP 403|
|skyapi.onedrive.live.com|both|False|omit (无SNI) @ 150.171.22.11 HTTP 400; replace baidu.com @ 150.171.22.11 HTTP 400; omit (无SNI) @ 2620:1ec:50::11 HTTP 400; replace baidu.com @ 2620:1ec:50::11 HTTP 400|
|source.pixiv.net|no_verified_bypass|False||
|spade.twitch.tv|omit_sni|False|omit (无SNI) @ 54.201.159.193 HTTP 400; omit (无SNI) @ 184.34.78.114 HTTP 400|
|ssl.gstatic.com|original_http_reachable|True||
|startpage.com|both|False|omit (无SNI) @ 67.63.52.232 HTTP 303; replace www.baidu.com @ 67.63.52.232 HTTP 303|
|static3.cdn.ubi.com|original_http_reachable|True||
|status.discord.com|intermittent_or_insufficient_control|False||
|status.discordapp.com|intermittent_or_insufficient_control|False||
|steam-chat.com|original_http_reachable|True||
|steamcdn-a.akamaihd.net|original_http_reachable|True||
|steamcommunity.com|both|False|replace www.valvesoftware.com @ 23.62.176.223 HTTP 200; replace baidu.com @ 23.62.176.223 HTTP 200; omit (无SNI) @ 23.62.176.223 HTTP 200|
|steamuserimages-a.akamaihd.net|original_http_reachable|True||
|stitch.withgoogle.com|no_verified_bypass|False||
|storage.live.com|original_http_reachable|True||
|store-images.s-microsoft.com|original_http_reachable|True||
|store.akamai.steamstatic.com|original_http_reachable|True||
|store.steampowered.com|original_http_reachable|True||
|store.ubisoft.com|original_http_reachable|True||
|stream.twitch.tv|no_public_endpoint|False||
|streamkit.discord.com|intermittent_or_insufficient_control|False||
|streamkit.discordapp.com|intermittent_or_insufficient_control|False||
|streamon.twitch.tv|no_verified_bypass|False||
|supervisor.ext-twitch.tv|original_http_reachable|True||
|support-assets.githubassets.com|original_http_reachable|True||
|support-dev.discord.com|no_verified_bypass|False||
|support.discord.com|omit_sni|False|omit (无SNI) @ 162.159.136.232 HTTP 302|
|support.discordapp.com|intermittent_or_insufficient_control|False||
|support.github.com|original_http_reachable|True||
|supporter-files.nexus-cdn.com|original_http_reachable|True||
|themes.googleusercontent.com|no_verified_bypass|False||
|thetvdb.com|omit_sni|False|omit (无SNI) @ 18.154.130.110 HTTP 200|
|trowel.twitch.tv|omit_sni|False|omit (无SNI) @ 184.34.172.116 HTTP 400; omit (无SNI) @ 52.11.230.218 HTTP 400|
|ttv-redirect.m7g.twitch.tv|no_verified_bypass|False||
|twitch.tv|omit_sni|False|omit (无SNI) @ 151.101.130.167 HTTP 301|
|update.greasyfork.org|both|False|replace baidu.com @ 96.126.98.220 HTTP 403; omit (无SNI) @ 96.126.98.220 HTTP 403; replace baidu.com @ 2600:3c01::f03c:95ff:fe58:20d3 HTTP 403; omit (无SNI) @ 2600:3c01::f03c:95ff:fe58:20d3 HTTP 403; omit (无SNI) @ 50.116.4.196 HTTP 403|
|upload.wikimedia.org|original_http_reachable|True||
|uploads.github.com|original_http_reachable|True||
|uptodown.com|omit_sni|False|omit (无SNI) @ 51.210.117.80 HTTP 301|
|url7195.discordapp.com|intermittent_or_insufficient_control|False||
|url9177.discordapp.com|intermittent_or_insufficient_control|False||
|url9624.discordapp.com|omit_sni|False|omit (无SNI) @ 162.159.135.233 HTTP 404|
|us-west-2.uploads-regional.twitch.tv|no_public_endpoint|False||
|user-images.githubusercontent.com|original_http_reachable|True||
|usher.ttvnw.net|original_http_reachable|True||
|v2ex.com|omit_sni|True|omit (无SNI) @ 172.66.133.207 HTTP 200; omit (无SNI) @ 172.66.137.6 HTTP 200|
|vercel.app|omit_sni|False|omit (无SNI) @ 216.198.79.67 HTTP 308; omit (无SNI) @ 64.29.17.67 HTTP 308|
|vimeo.com|omit_sni|False|omit (无SNI) @ 162.159.138.60 HTTP 302; omit (无SNI) @ 162.159.128.61 HTTP 302|
|vod-metro.twitch.tv|no_verified_bypass|False||
|vod-secure.twitch.tv|no_verified_bypass|False||
|vod-storyboards.twitch.tv|no_verified_bypass|False||
|web-static.archive.org|both|False|replace baidu.com @ 207.241.237.2 HTTP 404; omit (无SNI) @ 207.241.237.2 HTTP 404|
|wenxuecity.com|no_verified_bypass|False||
|wikibooks.org|original_http_reachable|True||
|wikidata.org|original_http_reachable|True||
|wikimedia.org|original_http_reachable|True||
|wikinews.org|intermittent_or_insufficient_control|True||
|wikipedia.org|intermittent_or_insufficient_control|False||
|wikiquote.org|intermittent_or_insufficient_control|True||
|wikisource.org|intermittent_or_insufficient_control|True||
|wikiversity.org|intermittent_or_insufficient_control|True||
|wikivoyage.org|original_http_reachable|True||
|wiktionary.org|original_http_reachable|True||
|wixmp.com|original_http_reachable|True||
|www.bbc.co.uk|no_verified_bypass|False||
|www.bbc.com|no_verified_bypass|False||
|www.docker.com|original_http_reachable|True||
|www.dropbox.com|both|False|replace baidu.com @ 2620:100:6017:18::a27d:212 HTTP 200; omit (无SNI) @ 2620:100:6017:18::a27d:212 HTTP 200; replace baidu.com @ 162.125.2.18 HTTP 200; omit (无SNI) @ 162.125.2.18 HTTP 200|
|www.github.com|original_http_reachable|True||
|www.github.io|original_http_reachable|True||
|www.google.com|no_verified_bypass|False||
|www.gstatic.com|original_http_reachable|True||
|www.pixiv.net|omit_sni|False|omit (无SNI) @ 210.140.139.155 HTTP 403|
|www.quora.com|replace_sni|False|replace fs.quoracdn.net @ 162.159.153.247 HTTP 403|
|www.steamcommunity.com|both|False|omit (无SNI) @ 23.14.132.227 HTTP 302; replace baidu.com @ 23.14.132.227 HTTP 302|
|www.twitch.tv|intermittent_or_insufficient_control|False||
|zh.wikipedia.org|intermittent_or_insufficient_control|False||

这套文件按连接标准判断，旧report.md及旧名单按应用内容标准判断，不能混用。证书候选不是自动批准的所有SSL错误放行名单。无QUIC测试。
