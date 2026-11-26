# 原始SNI可达的122个主机：省略/替换能力验证

本表不再要求原始SNI失败。301/403/404等有效HTTP响应均计连接成功。复核已存在的三轮对照，不新增网络请求；每个目标IP和已安排SNI模式均有至少三轮记录，无漏测组。没有已知替代SNI的主机只验证省略，不随意编造替代值。

本出口兼容省略/替换，不等于已证明其他出口也能绕过；其他出口可能另有DNS/IP/QUIC问题。证书例外候选不等于批准放行全部SSL错误。IPv4/IPv6分开，只有所有采样原生地址都通过的省略能力才进入直接名单。

## 所有采样原生IP省略可用，证书通过：52个

- `a.pixiv.org`
- `api.github.com`
- `api1.origin.com`
- `archiveprogram.github.com`
- `avatars1.githubusercontent.com`
- `avatars2.githubusercontent.com`
- `avatars3.githubusercontent.com`
- `camo.githubusercontent.com`
- `cdn.jsdelivr.net`
- `challenges.cloudflare.com`
- `checkout.steampowered.com`
- `classroom.github.com`
- `cloud.githubusercontent.com`
- `codeload.github.com`
- `desktop.github.com`
- `desktop.githubusercontent.com`
- `developer.github.com`
- `deviantart.net`
- `discordcdn.com`
- `fanatical.imgix.net`
- `fastly.jsdelivr.net`
- `fdroid.org`
- `files.nexus-cdn.com`
- `github.githubassets.com`
- `github.io`
- `githubapp.com`
- `guides.github.com`
- `hb.imgix.net`
- `hcaptcha.com`
- `help.steampowered.com`
- `in.appcenter.ms`
- `mega.co.nz`
- `opengraph.githubassets.com`
- `origin-a.akamaihd.net`
- `packages.elastic.co`
- `pages.github.com`
- `partner.github.com`
- `premium-files.nexus-cdn.com`
- `registry.npmjs.org`
- `services.github.com`
- `static3.cdn.ubi.com`
- `steam-chat.com`
- `steamcdn-a.akamaihd.net`
- `steamuserimages-a.akamaihd.net`
- `storage.live.com`
- `store-images.s-microsoft.com`
- `store.steampowered.com`
- `support-assets.githubassets.com`
- `support.github.com`
- `supporter-files.nexus-cdn.com`
- `www.github.com`
- `www.github.io`

## 所有采样原生IP省略可用，需证书例外：32个

- `analytics.githubassets.com`
- `api.dso.docker.com`
- `appcenter.ms`
- `avatars.akamai.steamstatic.com`
- `avatars.fastly.steamstatic.com`
- `avatars.githubusercontent.com`
- `avatars.steamstatic.com`
- `cdn.akamai.steamstatic.com`
- `central.github.com`
- `clientconfig.akamai.steamstatic.com`
- `collector.github.com`
- `community.akamai.steamstatic.com`
- `community.cloudflare.steamstatic.com`
- `community.steamstatic.com`
- `downloads.openwrt.org`
- `dropboxapi.com`
- `education.github.com`
- `enterprise.github.com`
- `ghcc.githubassets.com`
- `github-releases.githubusercontent.com`
- `github.dev`
- `githubstatus.com`
- `images-eds.xboxlive.com`
- `jsd.proxy.aks.moe`
- `media.steampowered.com`
- `objects-origin.githubusercontent.com`
- `ppa.launchpad.net`
- `raw.githubusercontent.com`
- `resources.github.com`
- `store.akamai.steamstatic.com`
- `uploads.github.com`
- `www.docker.com`

## 省略可用，但有IP或证书条件：15个

- `api.fanbox.cc`；已验证省略IP：210.140.139.155；未验证原生IP：104.18.41.140, 172.64.146.116
- `avatars0.githubusercontent.com`；已验证省略IP：185.199.111.133；未验证原生IP：185.199.110.133
- `docs.github.com`；已验证省略IP：185.199.108.154, 185.199.111.154；未验证原生IP：2606:50c0:8003::154
- `fanbox.cc`；已验证省略IP：210.140.139.158；未验证原生IP：104.18.41.140, 172.64.146.116
- `g.static.mega.co.nz`；已验证省略IP：94.24.37.161；未验证原生IP：2001:678:25c:2215::552, 66.203.127.23
- `help.github.com`；已验证省略IP：185.199.108.133；未验证原生IP：185.199.110.133
- `jsdelivr.pai233.top`；已验证省略IP：66.33.60.34；未验证原生IP：76.76.21.93
- `maps.wikimedia.org`；已验证省略IP：208.80.153.240, 2620:0:863:ed1a::2:b；未验证原生IP：198.35.26.240
- `pinimg.com`；已验证省略IP：151.101.192.84；未验证原生IP：151.101.0.84
- `pinterest.info`；已验证省略IP：151.101.64.84；未验证原生IP：151.101.0.84
- `raw.github.com`；已验证省略IP：185.199.108.133, 2606:50c0:8003::154；未验证原生IP：185.199.110.133
- `ssl.gstatic.com`；已验证省略IP：2001:4860:482b:7800::；未验证原生IP：142.251.151.120, 142.251.156.120
- `upload.wikimedia.org`；已验证省略IP：208.80.153.240, 2620:0:863:ed1a::2:b；未验证原生IP：198.35.26.240
- `user-images.githubusercontent.com`；已验证省略IP：185.199.109.133, 2606:50c0:8003::154；未验证原生IP：185.199.110.133
- `www.gstatic.com`；已验证省略IP：2001:4860:482a:7800::；未验证原生IP：142.251.152.120, 142.251.155.120

## 替换已验证，省略未验证成功：1个

- `cn.vuejs.org`；vuejs.org @ 104.21.55.229

## 只有间歇性成功，未达三轮：7个

- `github.com`
- `mediawiki.org`
- `wikibooks.org`
- `wikidata.org`
- `wikimedia.org`
- `wikivoyage.org`
- `wiktionary.org`

## 调整模式没有取得HTTP：15个

- `api.steampowered.com`
- `arkoselabs.com`
- `desktop.docker.com`
- `docs.docker.com`
- `img.shields.io`
- `login.docker.com`
- `login.steampowered.com`
- `maxcdn.bootstrapcdn.com`
- `nexusmods.com`
- `raw.incept.pw`
- `repo1.maven.org`
- `store.ubisoft.com`
- `supervisor.ext-twitch.tv`
- `usher.ttvnw.net`
- `wixmp.com`

## 文件说明

normal_122_sni_capability.json及CSV涵盖本组全部122个；normal_122_omit_sni_hosts.json为52个无需证书例外的直接省略名单。normal_122_certificate_exception_candidates.json保存32个证书条件及错误。normal_122_conditional_hosts.json保存逐IP条件。

capability_omit_sni_hosts.json等capability前缀文件涵盖全部331个，不再因原始SNI正常而排除。旧http_omit_sni_hosts.json是“本出口有必要绕过”的名单，两者语义不同。
