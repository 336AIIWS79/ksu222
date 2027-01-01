# AIIWSovoeSU 第三方分支（基于 KernelSU 官方 v3.3.1 源码）

## 目录内容
- dist/AIIWSovoeSU_v3.3.1-AIIWSovoeSU.1_33301_arm64-LKM.apk：最终成品的面具管理器（arm64-v8a，内嵌刚编译的 ksud 与已重绑证书/包名的 LKM；v2 签名）。
- dist/lkm/aarch64/*.ko：单独提供的已补丁 LKM 文件（证书哈希/长度/包名已绑定本分支）。
- dist/lkm/ksuinit-aarch64：官方 ksuinit 原样（用于 init_boot 补丁的 ramdisk）。
- dist/preview/*.png：由用户附图生成的自适应图标前景和 启动画面logo预览。
- dist/SHA256SUMS.txt：交付文件 SHA-256 校验清单。
- dist/AIIWSovoeSU_v3.3.1-fork-source.zip：完整源码快照（不含 build/target 缓存）。

## 签名密钥（自行妥善保管，不要外传）
- keys/AIIWSovoeSU.jks：PKCS12 格式，alias=aiwsvoe，RSA 2048，有效期 10950 天；密钥库及密钥口令见同目录 signing.properties（该文件含明文口令，请自行备份并限制访问）。
- keys/AIIWSovoeSU.cert.der / AIIWSovoeSU.crt.pem：导出证书（公钥）。
- 证书 SHA-256 指纹（小写十六进制）：851660f299ca8bba1ce4914a917e7f689aaf11561210e471aa71ec7dda741366（对应 DER 长度 866 字节 = 0x0362）。
- 该指纹已写入 kernel/Kbuild 的 KSU_EXPECTED_HASH/EXPECTED_SIZE（同时作为 KSU_PACKAGE_NAME=com.aiwsvoe.su）。只有用此私钥签名的 APK 才能被内核 is_manager_apk() 识别为管理器并拿到 root。

## 与官方 v3.3.1 的差异
1. kernel/Kbuild：KSU_PACKAGE_NAME=com.aiwsvoe.su（非 PR）、KSU_EXPECTED_SIZE=0x0362、KSU_EXPECTED_HASH=851660f2…1366。
2. userspace/ksud/build.rs：固定版本号 33301/3.3.1-AIIWSovoeSU.1，默认包名 com.aiwsvoe.su。
3. manager（app）：
   - manager/build.gradle.kts：固定版本 33301 / 3.3.1-AIIWSovoeSU.1。
   - manager/app/build.gradle.kts：defaultManagerPackageName=com.aiwsvoe.su，defaultManagerName=AIIWSovoeSU。
   - res：自适应图标改为由用户提供图片生成的位图前景+单色层；移除官方矢量图标/动画；启动画面改静态 PNG logo；默认与 zh-CN 字符串品牌名替换。
   - About/模块快捷方式页面图标改为直接显示新的彩色 PNG 图标。
4. 已重新编译并嵌入 APK 的 libksud.so（arm64-v8a）：来自本源码 cargo ndk 构建；LKM 预编译文件来自官方 v3.3.1 发布包（已核对发布 SHA-256），仅用 scripts/patch_lkm.py 精确重写三处常量：check_block() 的 cmp 立即数（0x33b→0x362）、SHA-256 证书哈希字符串、包名字符串。

## 说明与边界
- 本机无 Linux/DDK 环境，无法在本机从源码重新编译 GKI 内核模块（KernelSU 官方 LKM 由专用内核构建容器编译），因此 LKM 采用官方 v3.3.1 发布二进制并做与源码一致的常量重绑；管理器 APK 的 Java/Kotlin/C++/资源部分由本机 Gradle 重新编译（包含新的 ksud）。
- 只支持 arm64-v8a（内嵌 libksud.so 为本分支重编译的 arm64 版本，未构建 x86_64/riscv64 的 ksud 与对应 LKM）。
- 尚未在真机上安装/刷机验证；adb 当前无连接设备。安装时请确认设备已解锁并具备刷 init_boot/boot 能力。
- 刷机/救砖前请备份原机 init_boot/boot 镜像；本分支使用官方 ksuinit/内核加入逻辑，修补时由 App 内 ksud boot-patch 完成。
