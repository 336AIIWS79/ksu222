# AIIWSovoeSU 第三方分支 v3（基于 KernelSU 官方 v3.3.1；新签名密钥；包名 com.aiwsvoe.manager；源码 DDK 编译的 ko）

## 签名密钥（已轮换）
旧密钥（SHA-256 851660f2…1366）因曾上传公开仓库作废，只留 keys-OLD-LEAKED 识别用，不能再用。
现用密钥：keys/AIIWSovoeSU.jks（PKCS12，alias aiwsvoe，RSA 2048，10950 天），口令在 keys/signing.properties（明文，请立即备份并放到不公开的位置）。
当前证书 SHA-256：a6ec4d1b4e9658a89fdff1bcf4a540e7d56147cd0fdafbefc3dfefbda904353d
证书 DER 长度：866 字节（0x0362）。

## 本次 v3 改动（包名去 su）
- 管理器包名从 com.aiwsvoe.su 改为 **com.aiwsvoe.manager**（PR 变体 com.aiwsvoe.manager.pr）。
- 所有源码/工作流统一新包名：kernel/Kbuild 的 KSU_PACKAGE_NAME、manager/app/build.gradle.kts 默认包名、userspace/ksud/build.rs 默认包名、.github/workflows/build-ko.yml 的 env KSU_PACKAGE_NAME 与产物校验。
- versionName 升到 3.3.1-AIIWSovoeSU.3（versionCode 仍 33301）。
- ko 已由 GitHub Actions 用新包名重新编译（run 53182606382，8 个 KMI 全成功），每个 ko 内嵌字符串为 "welcome to KernelSU version 33301, package name com.aiwsvoe.manager"，旧 com.aiwsvoe.su 已不存在；证书哈希仍为 a6ec4d1b…353d（与 APK 签名证书一致）。
- 管理器 APK 由 Gradle 以新包名重新编译（com.aiwsvoe.manager / 3.3.1-AIIWSovoeSU.3），重新 repack + 新密钥签名。

## 与官方 v3.3.1 的源码差异
1. kernel/Kbuild：KSU_VERSION ?= 33301；KSU_PACKAGE_NAME ?= com.aiwsvoe.manager（PR=com.aiwsvoe.manager.pr）；KSU_EXPECTED_SIZE ?= 0x0362；KSU_EXPECTED_HASH ?= a6ec4d1b4e9658a89fdff1bcf4a540e7d56147cd0fdafbefc3dfefbda904353d。
2. userspace/ksud/build.rs：无 git 时回退 (33301, "3.3.1-AIIWSovoeSU.3")；默认包名 com.aiwsvoe.manager。
3. manager/build.gradle.kts：versionCode 33301，versionName 3.3.1-AIIWSovoeSU.3。
4. manager/app/build.gradle.kts：默认包名 com.aiwsvoe.manager，应用名 AIIWSovoeSU。
5. 图标/启动画面：由用户附图生成的位图前景 + 单色层 + 启动 PNG；主题色 #394354；About 和模块快捷方式显示彩色新图标。
6. 字符串（默认 + zh-CN）：home_working = "ws面具已启用希望你天天开心"；home_learn_kernelsu_url = https://github.com/336AIIWS79/ksu222（首页"了解 AIIWSovoeSU"跳转）。
7. .github/workflows/build-ko.yml：手动触发的 DDK 编译工作流，从 src/KernelSU-3.3.1 源码真编译 8 个 KMI 的 ko，编译后校验新证书哈希和 com.aiwsvoe.manager 包名后上传 artifact。

## 产物
- dist/AIIWSovoeSU_v3.3.1-AIIWSovoeSU.3_33301_arm64-LKM.apk：成品管理器（arm64-v8a，包名 com.aiwsvoe.manager，versionName 3.3.1-AIIWSovoeSU.3，v2 签名）。
- dist/lkm/aarch64/*.ko：GitHub Actions run 53182606382 源码编出的 8 个 KMI 的 ko。
- dist/lkm/ksuinit-aarch64：官方 v3.3.1 ksuinit 原样（SHA-256 365c66e5…）。
- dist/preview/*.png：图标/启动画面预览。
- dist/SHA256SUMS.txt：校验清单。
- dist/AIIWSovoeSU_v3.3.1-fork-source.zip：v3 源码快照（不含 build/target 缓存）。
- 注意：之前 v2 的 APK（旧包名 com.aiwsvoe.su）已从 dist 移除；手机上若装过旧包名版本必须先卸载（包名和签名都不同，不能覆盖安装）。

## 验证说明
- v3 APK 已通过 apksigner v2 校验，证书 SHA-256=a6ec4d1b…353d；用内核 check_v2_signature 等价逻辑验证为 ACCEPT（is_manager）；官方 KernelSU 与旧泄露密钥均 REJECT。
- 未在真机安装/刷机验证（adb 当前无连接设备）。刷 init_boot/boot 前请自行备份原镜像。
