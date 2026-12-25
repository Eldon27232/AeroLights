# AeroLights D5

[English](README.md) · [英文许可证](LICENSE) · [许可证中文译文](LICENSE.zh-CN.md)

**航空灯光纪念卡 · R93AF · 非商业源码开放硬件**

AeroLights D5 是一张轻薄的双面航空灯光纪念卡，设有正反各 32 颗、共 64 颗独立控制 LED，采用 CH592F 蓝牙、无源 NT3H2111 NFC、UFX023540 可充电电芯与 USB-C 充电，具有密封结构设计意图。本仓库公开的是实际完成的 R93AF 工程：整机标称 **96 × 62 × 4.98mm**，核心板 **1.0mm 四层**，两片完整 **0.8mm** 饰板。后续 3.98mm 宣传渲染模型不是独立验收的电气、机械硬件版本。

## 已公开的工程文件

| 目录 | 内容 |
|---|---|
| [hardware/core/](hardware/core/) | 完整可编辑 R93AF KiCad 10.0.9 原生工程：原理图、完整PCB版图、工程规则、项目符号库、实际引用封装与模型 |
| [hardware/manufacturing/core/](hardware/manufacturing/core/) | 核心普通四层[原始 Gerber ZIP](hardware/manufacturing/core/Gerber.zip)、[14 个独立 CAM 文件](hardware/manufacturing/core/CAM/)、BOM/CPL 与条件工艺表 |
| [hardware/decoration/](hardware/decoration/) | R90A1 A/B 两份真实嘉立创 EDA 专业版饰板原生工程及展开的可编辑源文件 |
| [hardware/manufacturing/decoration/](hardware/manufacturing/decoration/) | A、B 两款饰板各自原始 Gerber ZIP 与各 11 个独立 CAM 文件 |
| [hardware/optics/](hardware/optics/) | 真实 64 颗航灯光轴及独立控制映射 |
| [hardware/mechanical/exports/](hardware/mechanical/exports/) | 一体式中框原始 STEP/STL 与正反饰板基体 STEP |
| [hardware/mechanical/frame_source/](hardware/mechanical/frame_source/) | 独立中框重建配方、30 个原始 WKT 几何输入及依赖版本 |
| [verification/](verification/) | 原数字校验、逐对象例外、灯位对应与充电/休眠电流计算证据 |

依作者明确决定，现已公开完整核心 PCB、两款饰板的真实版图及原始 CAM。对应校验值见 [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json)。本仓库不包含完整机械总装重建归档、厂商原始参考文件、原始媒体、私人采购记录。本次完成版本仅为硬件工程，未开发完成固件或 Android 应用。

## 第三方权利

PCB 包含由 TI AN043 参考设计派生的 IFA 天线封装；饰板原生 EDA 工程含嘉立创 EDA 默认模板资源及飞机型号标识。作者决定公开实际集成工程的完整板图与 CAM，但 AeroLights 许可证仅覆盖作者依法享有权利的原创部分，**不对第三方参考设计、商标、软件或模板等材料重新授权，也不宣称相关第三方的独立授权已确认**。各第三方材料仍适用对应权利及条款，使用、修改、转发、制造前请参阅[第三方声明](THIRD_PARTY_NOTICES.zh-CN.md)及[发布状态](RELEASE_GATE.zh-CN.md)。未单独转载 TI 原 Gerber/DXF 参考包、原厂图册/资料、航空照片、宣传音乐等，亦未公开私人信息。

## 工程状态

原 R93AF 数字验证：活动 ERC 0、活动 DRC 0、未连接 0、图板差异 0。全严重级别报告保留逐对象 ERC 例外 50 项、DRC 例外 14 项，未整类别关闭规则。原核心板 SHA-256 为 `d9da91620c486eb2d986621830e7b428e7670638bd5a0b674bc0e58bf5f75343`。独立中框重建配方已通过静态输入核对；其导出模型来自此前实际验证的 R93AF 数字工程，不代表已经重新进行实物测量。

所公开的乃工程样品资料，并非批准投产文件、安全认证或防泼溅、射频、电池及光学性能的实测证明。制造前仍需进行相应实物验证，使用者须遵守适用法律和安全标准。

## 许可证

版权所有 © 2026 eldon。

采用 [**AeroLights Non-Commercial Source License v1.0**](LICENSE)，自定义非商业源码开放许可，**不是** OSI 认可的开源许可，也未通过 OSHWA 开源硬件认证。允许依许可条款个人非商业学习、修改、自用制造及免费同许可分享。商业制造、收费代工或组装、团购、销售、众筹及商业推广必须事先取得作者书面授权。遵循英文 LICENSE 正文；[中文译文](LICENSE.zh-CN.md)仅供参考。第三方的权利不在此授权之内。
