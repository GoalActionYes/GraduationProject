# 第一关　雨庭试径

你控制一颗瓷球，从廊下出发，经过泥土、浅水和月门。被泥沾过的球入水时出现一次涟漪，洗净后到达圆盘，墙面显示 RAIN COURT / CLEAR。这个关卡用来练习玩家看得见的材质状态、状态判定和构图。庭园造型采用引擎基础体，作者可以逐件拆开和重摆。

[实机过程回放](Evidence/RainCourtPlay.webp) · [起点](Evidence/CourtStart.jpg) · [泥区](Evidence/CourtClay.jpg) · [入水](Evidence/CourtWater.jpg) · [终点](Evidence/CourtClear.jpg)

## 打开和重摆

1. 在本机双击 [PlayRainCourt.cmd](../PlayRainCourt.cmd) 可用已安装的 UE 5.8.4 直接试玩。窗口中点击一次，WASD 滚动，移动鼠标绕球观察，R 回起点并清空状态。独立窗口用 Alt+F4 退出。
2. 跟做时打开 TouchAndTrigger.uproject，在内容浏览器进入「内容 → Game → Maps」，双击 L_RainCourt，然后点击运行。编辑器内按 Esc 返回搭建状态。
3. 在内容浏览器复制地图，命名为 L_RainCourt_Study。地图副本可以重摆场景；两张地图仍引用相同的蓝图和材质。要改核心图表，先复制对应资产并在练习地图里替换引用。

## 1　先让一颗球走完路线

UE 坐标单位为厘米。创建空关卡，用 Cube 当承重底板，中心设为 (1420,0,-27)，尺寸为 (3360,1080,54)。引擎默认 Cube 边长为 100，输入缩放时将尺寸除以 100。把 BP_CourtBall 从 Content/Game/World/RainCourt 放到 (-110,0,53)，Auto Possess Player 设为 Player 0。添加 Player Start。点击运行，先用 W 前进，再按 R 回来。

BP_CourtBall 来自原项目滚球蓝图的副本。BallMesh 模拟物理，RollInput 把相机朝向换算成施加给球的力矩。打开 RollInput，沿四个 Is Input Key Down 检查 W、S、D、A；CheckReset 使用 R。BeginPlay 把初始俯角设为 -16°，关卡实例的 MaxSpeed 为 580。球体直径约 100 厘米。先在空地把相机和操控调好，再加景。

## 2　只用体块安排近、中、远景

从起点沿世界 +X 方向走约 30 米。先放 3 个标记，X 约为 540、1240、2855，依次对应泥、水、终点。月门在 X=2580。留下中间通路，两侧加 3 处种植池。廊柱在 Y=±545，屋梁在 Z=400 附近。用木梁框住近景，远处用圆门框住终点。回到玩家相机检查球轮廓和地面入口。

铺装采用 16×5 块薄石板，单块约 202×205×10。承重由连续底板承担。装饰石板、泥片、水片和终点薄盘使用 Actor 的 Enable Collision 关闭碰撞。重新打开关卡后再滚一次。制作中仅关组件碰撞曾导致重载后恢复阻挡，球高速过水时会被薄片顶起。

月门由 32 块石料沿半径 178 的圆环排列，圆心高 152。想先验证路线，可直接把成品地图大纲的 MoonGate 分组复制过来。调整门时连同屋盖和两边短墙一起平移，留下直径 100 的球可以通过的净空。Landscape 分组是外围树冠、石块、院墙与远山，避开球的碰撞路线。

## 3　用少量材料区分干、湿、泥

打开 Content/Game/World/RainCourt。石板和木梁的 Base Color 由两种颜色通过 Lerp 混合，Alpha 读取自制灰度纹理 R 通道。源图位于 [SourceArt/RainCourt](../SourceArt/RainCourt)。灰度图关闭 sRGB，Texture Sample 设 Linear Color。先用一个石板、一个球和一盏灯比较材质。

| 材质 | 主要参数 | 肉眼检查 |
| --- | --- | --- |
| M_Slate / M_WetSlate | Roughness 0.73 / 0.23，湿石底色更暗 | 同一方向的天光在湿石上形成更窄、更清楚的反射 |
| M_CleanGlaze / M_WashedGlaze | Roughness 0.28 / 0.14，洗后釉色略偏青灰 | 起点和洗后两张球面高光能区分 |
| M_Ceramic | UV0 遮罩混合瓷色与泥棕色，并在 0.28 与 0.78 间混合粗糙度 | 转动球，较粗糙的泥斑一直贴在球上 |
| M_ClaySoil / M_StillWater | 两层薄表面使用 Masked，不规则边缘写入 Opacity Mask | 核对地面贴合和边界，正视、斜视各看一次 |

自己重做泥斑时，先用 UV0 → SphereMask 得到单块稳定斑，再接 Lerp。改变球旋转检查稳定性。成品 M_Ceramic 的 Alpha 使用一条带扰动的 UV 边界和一块小斑，便于观察滚动。当前以切换预制表面表现沾泥、洗净；逐接触点积累与局部擦洗属于下一阶段。

## 4　接起三个状态和一个终点

打开 BP_ClayContact 的事件图。用 ActorBeginOverlap 的 OtherActor 和 GetPlayerPawn(0) 比较，相等时再取球的 StaticMeshComponent，对材质槽 0 调用 SetMaterial。四个触发器都用这个玩家过滤。按下表放置蓝图。数值是盒子半尺寸，移动视觉区域时同步移动盒子。

| 蓝图 | 中心坐标 | 行为 |
| --- | --- | --- |
| BP_CourtReset | (-110,0,45)，半尺寸 (90,120,60) | 赋 M_CleanGlaze，隐藏终点铭牌。R 将球送回此区 |
| BP_ClayContact | (540,0,38)，半尺寸 (119,180,48) | 赋 M_Ceramic |
| BP_WashContact | (1240,75,36)，半尺寸 (285,98,46) | GetMaterial(0) 等于 M_Ceramic 才赋 M_WashedGlaze，并写入涟漪参数 |
| BP_CourtArrival | (2855,0,65)，TriggerBox 实例缩放 (2.5,2.5,2) | GetMaterial(0) 等于 M_WashedGlaze 时找到 BP_EndInscription，取消 Hidden In Game |

把 BP_EndInscription 放在终点后方，面向起点，文字设 RAIN COURT / CLEAR，起始隐藏。本关以材质引用直接作为三个离散状态，方便打开图表就能核对。若你把球面改成动态材质实例，记得将状态改成独立枚举，再让枚举同时驱动画面与终点。

## 5　入水瞬间只做一圈传播的扰动

打开 BP_WashContact，沿切换材质后的白色执行线检查 MPC_RainCourt。ContactTime 写入 Get Game Time in Seconds，ContactPosition 写入玩家球当前世界位置。M_StillWater 用 Absolute World Position 和参数中的 XY 得到到接触中心的距离。材质 Time 减 ContactTime 得到波龄。波峰以约 190 厘米/秒向外移动，1.5 秒内衰减。Normal 输入接波形造成的法线偏转，底色保持稳定。

第一遍只调整传播速度，第二遍再调强度。慢滚、快滚、停在水中各做一次。本关用球心的水平投影近似接触点，以一次有效清洗触发涟漪。后续若制作飞溅，可让 Niagara 共用这个位置，再依据滚动速度调节数量。

## 6　布光、复测与作品集留证

保留方向光、Sky Light、Sky Atmosphere 和薄雾。方向光俯角约 38°，光源角度为 5°，无界后处理体曝光补偿 -1.5。先锁住同一机位观察干湿变化，再检查移动中泥斑是否还读得清。地面有足够层次之后，再用高质量石板、树冠和廊架替换现有体块。

按顺序接触泥土、入水、穿门，应显示通关文字。R 回起点后应恢复干净釉面并隐藏文字。另做两次反例：直接从干地到终点、干净球先进水区。前者保持铭牌隐藏，后者保留初始釉面。变更材质引用、相机、触发盒大小或路面碰撞后重走这三条路线。

本次 UE 编辑器内使用键位注入验证 W、A、S、D 和 R。正向路线由 W 驱动物理球滚过三区；反例通过在运行时摆放球单测触发条件。实机回放以固定节奏播放抽取的游戏画面，适合观察状态顺序。帧率、真实玩家首玩辨认度和独立打包版本仍待专项验证。

作品集可以并列放概念目标、灰盒路线和最终实机镜头，标清各自来源。第一轮保留这四帧，下一轮只换一组石材或一组植被，在相同机位复拍，让观众看到你的技术美术判断如何改变画面。
