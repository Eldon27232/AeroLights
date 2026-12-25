# 第三方权利声明

[English](THIRD_PARTY_NOTICES.md) · [项目说明](README.zh-CN.md)

AeroLights 自定义许可证仅覆盖作者依法享有权利的原创项目内容。作者已明确要求公开实际 R93AF 集成工程的完整 PCB、A/B 饰板版图及 CAM，同时保留原始工程数据和相关第三方声明。本次公开不代表授予第三方权利、去除第三方署名或已经确认此前未核实的第三方授权。

## TI AN043 参考天线

核心板含项目本地封装 `AL:TI_AN043_IFA_USB_OriginalGerber`，实际原始封装说明记载其 2.4GHz IFA 印刷天线由 TI 的 `IFA_USB.spl` 派生。本次公开真实已验收的核心 PCB 原生版图、项目本地封装及对应原始 CAM，作为 AeroLights 集成硬件设计的组成部分，并非单独转载 TI 原参考设计压缩包。R93AF 的无线主控为 WCH CH592F，而不是该 TI 参考中的 CC2511。

参考来源：[TI AN043（SWRA117D）](https://www.ti.com/lit/an/swra117d/swra117d.pdf#page=4)、[TI 使用声明](https://www.ti.com/legal/important-notice-and-disclaimer.html)、[版权条款](https://www.ti.com/legal/terms-conditions/copyright.html)、[在线使用条款](https://www.ti.com/en-us/legal/terms-conditions/terms-of-use)。

TI 已公布的设计资源条款限定于使用相关 TI 产品的应用，并不建立无限制再分发许可。参考派生部分依法归其权利人所有；针对当前 CH592F 应用的 TI 独立授权**尚未确认**。作者获知此边界后明确决定公开真实集成板图和 CAM，但未声称取得 TI 授权。功能性几何和可受版权保护的表达在适用法律下可能有不同的处理，本技术审查未作法律判定。接收者再使用或再分发前须自行判断适用条款。未单独附带 TI 原始 Gerber/DXF、原参考 ZIP 或原厂 PDF。

## 飞机插图、型号标识及字体

原 Phase01 工程记录说明飞机线稿根据事实尺寸、照片参考手工构建 Bézier、圆形等几何，未自动描摹照片或复制制造商品牌图标。Airbus、Qantas、A350、VH-OJA 及零件品牌型号用于识别所示飞机或元件；各第三方名称与商标权利保留，不代表获得联名、商业化、背书或复制原厂图纸和照片的授权。本次依作者决定公开原生饰板版图和 CAM，未分发原厂手册、课程插图或参考照片。

公开参考来源：[Airbus A350 Aircraft Characteristics](https://aircraft.airbus.com/sites/g/files/jlcbta126/files/2025-07/AC_A350_20250715.pdf)。原项目记录另有用于几何核对的后续内部参考修订版本。链接并不等于授权转载原厂文件。

原 Phase01 排字采用 Saira（Copyright 2020 The Saira Project Authors，[上游项目](https://github.com/Omnibus-Type/Saira)），静态化字重、字宽依据 SIL OFL 1.1。生产文件中的字形为几何图形，不分发字体程序。[OFL 正文](https://openfontlicense.org/open-font-license-official-text/)与[字体使用说明](https://openfontlicense.org/how-to-use-ofl-fonts/)区分字体生成的作品与字体程序再分发。

## KiCad 项目库与嘉立创 EDA 模板

KiCad 10.0.9 原生工程含实际引用的项目本地元件定义及标称工程模型，原始源文件元数据保持不变。不包含 KiCad 应用执行程序或整套官方库。若其中有来自 KiCad 官方标准库的数据，仍遵守原条款；独立抽取的库数据不自动适用本项目非商业许可证。参考 [KiCad 库许可证](https://www.kicad.org/libraries/license/)（CC BY-SA 4.0 与设计输出例外不当然覆盖独立分发的库合集）及 [KiCad 许可证](https://www.kicad.org/about/licenses/)。制造商品牌名称与功能尺寸不代表取得其原厂图纸权利；标称封装模型是工程重建，不是原厂认证模型。

A/B 原生 *.epro2 项目含默认原理图模板中的 JLCEDA 图标，保持原始资源数据与署名。这是第三方 EDA 资源，不是 AeroLights 原创商标，自定义许可证不向其重新授权；本次依作者要求公开原生设计工程，不将该模板作为独立改名、重新授权的素材发布。

## 未公开的材料

未转载原 OEM 参考图册与数据手册、航空照片、课程资料、第三方原始产品网页、私人采购记录、字体程序、第三方软件执行文件、固件 SDK、宣传视频及音频。完整机械总装重建归档保留在仓库之外；独立中框重建配方和几何输入已提供。相应的外部依赖按各自许可证单独安装。
