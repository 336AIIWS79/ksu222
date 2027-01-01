# AIIWSovoeSU 第三方分支 v2（基于 KernelSU 官方 v3.3.1，新签名密钥 + 源码 DDK 编译的 ko）

## 重要：密钥已更换
旧密钥（CN=AIIWSovoeSU，SHA-256 851660f2…1366）及其口令曾上传到公开仓库 336AIIWS79/ksu222，已视为泄露作废，只归档在 keys-OLD-LEAKED 仅供识别旧包，绝不能再用于签名。
新密钥：keys/AIIWSovoeSU.jks（PKCS12，alias aiwsvoe，RSA 2048，10950 天），口令见 keys/signing.properties（明文，请立刻备份后从任何联网/公开位置移除）。
新证书 SHA-256（小写十六进制）：a6ec4d1b4e9658a89fdff1bcf4a540e7d56147cd0fdafbefc3dfefbda904353d
新证书 DER 长度：866 字节（0x0362）。

## 本目录文件
- dist/AIIWSovoeSU_v3.3.1-AIIWSovoeSU.2_33301_arm64-LKM.apk：v2 成品面具管理器（arm64-v8a；内嵌源码重编的 ksud 与 GitHub Actions 从源码真编译的 8 个 KMI 的 ko；v2 签名）。
- dist/lkm/aarch64/*.ko：GitHub Actions 用官方 DDK 容器从本分支源码编出的 kernelsu.ko（8 个 KMI，均硬编码新证书哈希 a6ec4d1b…353d、长度 0x0362、版本 33301、包名 com.aiwsvoe.su）。
- dist/lkm/ksuinit-aarch64：官方 v3.3.1 ksuinit 原样（与 v3.3.1 发布包 SHA-256 365c66e5… 一致）。
- dist/preview/*.png：由用户附图生成的自适应图标前景和启动画面 logo 预览。
- dist/SHA256SUMS.txt：交付文件 SHA-256 校验清单。
- dist/AIIWSovoeSU_v3.3.1-fork-source.zip：源码快照（不含 build/target 缓存），含 .github/workflows/build-ko.yml 与更新后的 kbuild/字符串。

## 与官方 v3.3.1 的源码差异（源码见 zip）
1. kernel/Kbuild：KSU_VERSION ?= 33301（固定内核版本，与管理器 versionCode 对应）；KSU_PACKAGE_NAME=com.aiwsvoe.su；KSU_EXPECTED_SIZE=0x0362；KSU_EXPECTED_HASH=a6ec4d1b4e9658a89fdff1bcf4a540e7d56147cd0fdafbefc3dfefbda904353d。
2. userspace/ksud/build.rs：无 git 时回退版本 (33301, "3.3.1-AIIWSovoeSU.2")，默认包名 com.aiwsvoe.su。
3. manager/build.gradle.kts：固定 versionCode 33301 / versionName 3.3.1-AIIWSovoeSU.2。
4. manager/app/build.gradle.kts：默认包名 com.aiwsvoe.su，应用名 AIIWSovoeSU。
5. 图标/启动画面：由用户附图生成的位图前景+单色层+启动 PNG；Artwork/主题色 #394354；About 与模块快捷方式图标显示彩色新图标。
6. 字符串（默认 + zh-CN）：首页运行状态 home_working = "ws面具已启用希望你天天开心"；首页"了解 AIIWSovoeSU"链接 home_learn_kernelsu_url = https://github.com/336AIIWS79/ksu222（HomeMaterial.kt / HomeMiuix.kt 都读取该字符串）。
7. 新增 .github/workflows/build-ko.yml：手动触发的 DDK 编译工作流，从本仓库 src/KernelSU-3.3.1 源码真编译 8 个 KMI 的 kernelsu.ko 并校验新证书哈希/包名后上传 artifact（已成功跑通一次，run 53177070274）。

## 产物来源
- 8 个 ko（dist/lkm/aarch64）来自 GitHub Actions 工作流 run 53177070274 的 artifacts，非二进制补丁；每个 ko 的 .modinfo/内容中可验证到新证书哈希、包名 com.aiwsvoe.su、版本 33301；反汇编 check_block 中为 cmp w?, #0x362。
- v2 APK 内嵌的 libksud.so 由本机 cargo-ndk 从同一源码重编（内部嵌入上述 8 个源码编出的 ko），由 repack_apk.py 以新密钥 v2 签名。
- 未在真机安装/刷机验证；adb 当前无连接设备。请自行备份 init_boot/boot 再刷。

## 旧版 v1 处理
dist 中 v1（3.3.1-AIIWSovoeSU.1，旧密钥签名，证书哈希 851660f2…）已移除，不再使用。若你手机上装过 v1，必须先卸载再装 v2（签名不同，无法覆盖安装）。
