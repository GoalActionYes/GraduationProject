# 雨庭目标帧 · UE 复刻记录

[最初确认的参考](Evidence/RainGardenTargetReference.png) · [AI 最终效果目标](Evidence/RainGardenFinalArtTarget.png) · [当前 UE 实拍](Evidence/RainGardenDrainageUE.png) · [本机试玩](../PlayRainGardenTarget.cmd)

地图是 `/Game/Game/Maps/L_RainGardenTarget`，从已验证路线图 L_RainGardenRealism 派生。世界大纲 `Target frame/04 Review` 下，主审片相机 `Target frame review camera` 位于 (1200, 0, 177) cm，Pitch −10.4°，水平 FOV 77°。对应 1920 × 1080 实拍的球心为 (1735, 0, 26.2) cm。前后对照保留了旧机位的参数。普通试玩沿用原滚动相机与控制。

本机总评入口。[Windows 试玩包](../Saved/GardenBuild/RainGardenDrainageReview/Playable/Windows/TouchAndTrigger.exe) · [整景对照](Evidence/RainGardenDrainageCompare.jpg) · [过门全程](../Saved/GardenBuild/RainGardenDrainageReview/RainGardenDrainageRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenDrainageReview/RainGardenDrainageSlow.mp4)

## 整景制作方案与开工验证

目标是在 UE 中交出一座能从庭院滚进林径的雨后庭园。在 [AI 目标图](Evidence/RainGardenFinalArtTarget.png) 对应的主机位，瓷球贴地，连续石路把视线引向月门，右侧浅水收到门外和竹影的局部反射，门后看得出近树、中段小径和远处天光。参考原帧提供低视点、背光和地面反射关系，AI 目标图确定庭园构图。玩法视角以原跟随相机实录为准。

### 制作人开工单

先填目标帧、试玩起终点、强制通过的镜头、最大工时和本轮停手条件。这轮的观察点是出生、球前湿石、月门门槛、进门后林径。固定审片相机检验目标相似度，原跟随相机检验玩家是否找得到方向，侧面慢滚检验球底和铺地。三种镜头用同一张地图。在开始制作前保留基线地图、截图、路线和能启动的包。美术评审看整帧与移动画面，流程评审查进门、制动和复位，制作人决定画面取舍和是否追加工时。

1. **头 45 分钟验证最危险的依赖。** 在同一张小场景用现有资源把单层铺地、球、月门和两层远景先摆到位。用真实游戏镜头滚过门槛。然后布一个门外主光，做一处包含石面低洼、湿边和反射的水样，在两种镜头下看。到点就用实拍决定继续、回退或缩小范围。若要新引入 Fab、Tripo 或其他管线，只用一件样品证明比例、材质、碰撞、导入和打包。失败即回现有资产。
2. **第 2 小时给第一版整景和路线录像。** 顺序是尺度与通路 → 门墙和远景轮廓 → 门外受光和曝光 → 湿石及浅水 → 细节。先建立一处墙脚或湿石的材质基准，在同一束光和相同纹理尺寸下对齐同类资产。积水放在低洼，苔长在接缝，落叶和碎石沿边聚集。白模时就要能讲清台阶、花槽和墙脚为什么在这里。
3. **第 4 小时冻结结构，第 6 小时冻结交付。** 每个主问题最多两种处理方案，用同机位和走动画面挑选。光、石、水在整景汇合后统一存盘、烘焙、打包。第 6 小时交整帧和试玩证据；确有明确差距和下一项可验证变化时，由制作人决定是否加时，单轮上限 12 小时。若基线已可玩而美术试验失败，交基线、对照和失败原因。
4. **玩法效果使用同一套开工方法。** 电、虫群、草、水、沾染和传送各先做一处输入、一次干净触发和一种清晰反馈。原型同时规定触发条件、反馈持续时间以及重复触发或复位。原型通过后再接入主路线。这段雨庭给水和沾染提供共同测试环境，其余效果在独立样段各自验收。

从现有提交能看到反射、石面与远景曾反复交替修改，并多次重新截图、烘焙和打包。记录没有逐段耗时，无法给出浪费了多少小时。以后记录目标、基线、验收证据、实际工时和停手决定，同一阶段只在整景检查点汇报。

### 整体判断

当前可玩整景覆盖近处瓷球与湿石、中段花槽和月门、门后的分层竹林与林径。左墙的灰泥断面和砌体已能从主机位辨认，右下长水洼已按石板起伏分开。主机位可读出球、门和远处小径。林径尽头现在有交错的树干和上升的林土。与目标同屏比较，门洞深处仍偏灰，林冠的疏密和受光、右侧近水及石板的局部反光也有差距。总评时可先看一张整图，再看跟随镜头从庭院进林的亮度过渡。[当前实拍与目标](Evidence/RainGardenHorizonCompare.jpg)

复做这段雨庭时，先用可玩的单层道路和月门定相机，再逐步加入真实尺度的石板、树干与叶冠、主光、湿润材质和局部水面。固定主机位和球位、自动录同一段慢滚，以及由同一份石板高程派生水面和湿边贴图，可以节省重复检查时间。选择最终强度时仍要实际看两张图和一次穿门过程。想调得更粗糙时，先判断要改变的是材质反光还是板沿形状。想让远处更亮时，先在引擎中检查挡光的枝叶，再试局部天空和雾。[石板几何对照](Evidence/RainGardenChippedCompare.jpg) · [门洞透光对照](Evidence/RainGardenSkyBreakCompare.jpg)

### 资产与技术路径

| 场景部分 | 主方案 | 进入正式制作前怎么证实 |
| --- | --- | --- |
| 近景瓷球、石路、左右花槽和墙脚 | 沿用实测球径、路面碰撞和单层铺地。带尺寸的压顶、柱脚、石口用现有 Blender 源网格调整；优先复用现有扫描纹理。先解决承重、收边和接地，再统一同类石材的 Base Color、纹理尺度和粗糙度。 | 同时看中性光的主机位和右侧贴地视角。压顶、石基、木柱有明确连接，路面无悬浮石片、重叠层或侵入滚道的碰撞。 |
| 中景月门、墙瓦与门口来光 | 复用门圈、瓦檐和墙体；用门外较亮的光源、庭院遮挡、少量回光建立明暗层级。固定曝光审核灯光。 | 在现有地图临时试一次联动布光。主机位能同时读出球底、门洞和前进路径，门槛视角仍能辨认门后路面。 |
| 远景林径、树干和天光 | 用现有网格重排近中远三层。只有现有树形或砌体无法满足轮廓时才试外部资产。Fab 适合需要真实纹理和断面的扫描件；Tripo 适合单件独特静态道具，先验证生成物再决定是否使用。 | 外部资源先取一件，在 UE 核对尺寸、授权、材质通道、近拍接缝、碰撞与打包。未通过就继续使用本地资产。远景从门前、门槛和进入林后各看一次。 |
| 湿石与积水 | 干湿石共享同一份石材与纹理尺度，湿区用遮罩改变底色、粗糙度和法线。局部低洼另有水面，沿用基于石面低处的裁切。结构和灯光定下后统一更新倒影。 | 对照固定机位、横移和慢滚。能分辨潮湿石面、浅水边缘、池中倒影；横移时反射过渡自然，球与地面的接触始终可读。 |

本机已复验 Windows 包可以脱离编辑器启动，直接加载 `L_RainGardenTarget`，进程以退出码 0 结束。现有实录覆盖出生、月门和林径，路线有 251 个地面命中样本，右侧慢滚有 160 个地面命中样本。固定审片可重复使用实测机位和球位。这些证据支持继续用现有工程做整景收敛。目标天光与水面形状能否同时达到，仍需在 UE 做一次联动试验；Fab 或 Tripo 的新资产也须在实际导入后判断。[本机基线包](../Saved/GardenBuild/RainGardenShoreTransmissionReview/Playable/Windows/TouchAndTrigger.exe) · [实录与采样说明](#用岸线距离把浅水接到湿石上)

### 整景收尾计划

基线为 `84646c1`。从 [同机位对照](Evidence/RainGardenWholeFrameCompare.jpg) 判断，当前庭院的近、中、远景已接通。最明显的差距是月门内远处天光偏灰、门前右侧水面反射亮底偏弱、球前石板起伏偏平。这三项按依赖顺序解决。先确定门外能照进来多少光，再决定水能反出多少，最后根据定下的受光判断石材变化。新素材和局部纹理样稿都要在这套照明下证明有价值。

开工依据来自上一轮联调。主机位门洞高亮约从 168 升到 174，右侧湿石第 98 百分位约从 110 升到 117，且两段随球相机实录均通过复核。相同选区的目标读数约为 226 和 154。这个结果证明当前工程里的布光和反射可继续调整，目标亮度差能否在保留游戏辨识度时收敛仍需验证。本次也重新独立启动了基线包，确认加载目标地图并以退出码 0 结束。[整帧联调记录](#整帧统一墙面湿石与林径的光色) · [启动日志](../Saved/GardenBuild/RainGardenWholeFrameReview/PlanBaselineReplay.log)

| 时间 | 要得到的证据 | 遇到阻碍时怎么收工 |
| --- | --- | --- |
| 0–45 分钟 | 复跑基线，固定审片相机、球位和曝光。只动门外来光与主要遮挡，做一组同机位开关对照。同步看右侧水面和穿门画面，判断是否有可能同时得到明亮门洞、可读的林径和合理的倒影。 | 找到主因。遮挡导致的暗部先调轮廓。倒影失真先验证重烘焙。若来光加强导致林径或球难读，恢复基线并记录证据。 |
| 45 分钟–2 小时 | 把通过的门外光和浅水反射合进整图，顺序为灯光、立方体、局部水面。主机位看门和地面的亮部层级，正常镜头看水边横移，穿门看远近层次是否连续。第 2 小时给制作人一张整图和一段跟随镜头。 | 每个问题最多对照两种处理。测试后仍不能同时改善固定帧和移动镜头时，保留表现较好的可玩版本，交整图和差距。 |
| 2–4 小时 | 在定下的亮度下比较现有铺地与局部石板起伏样稿。看缝边、石面、水边能否读成同一层铺装。慢滚时能辨认球面转动和落地，侧移时石板和水的边界保持连贯。 | 若只是放大后才成立，或抢走球到月门的视线，用原石材收工。只有实拍确认是几何轮廓问题时才改网格。 |
| 4–6 小时 | 冻结场景，出同版本目标与 UE 前后对照、全程和慢滚实录、Windows 包。独立启动包，检查从庭院滚到林径及复位。记录资产来源、参数、操作步骤和失败方案的截图。 | 优先交可玩的整景、实拍对照和剩余差距。第 6 小时交总评，由制作人决定是否继续。 |

美术评审用同机位和移动镜头判断光线、材质和空间是否可信。流程评审从 Windows 包启动，检查接地、通路和复位。制作人审的是目标与整景相似度，以及是否值得追加预算。每一步汇报带一份实拍证据和下一步决定。虫群、电荷和传送仍按 [游戏交付计划](Progress.md) 做各自原型与路线验收。

前一轮的提交记录密集地交替修改反射、墙面、铺地及远景光。多次独立取证有助于定位，但整景本来共享同一套照明和倒影依赖，逐项定稿带来重复截图、烘焙和验收。已有记录能还原改动次序，无法精确区分投入和等待时长。后续只在整景关键节点汇合、重烘焙和打包。

| 目标里的关系 | 当前场景实现 | 美术评审 |
| --- | --- | --- |
| 左墙剥落，花槽下断石承重 | 灰浆背层、可见砌体和剥落灰泥为三个独立网格。两块断石靠在花槽和侧边铺地 | 能看出分层。石砌颜色和断石断面仍偏暗，粗糙度和局部结构可继续对照 |
| 一层铺地，右侧几段浅水 | 连续石铺到门圈，侧槽按高度裁出透明水面，门边石脊将水分段 | 正常时钟下，已实测球沿中线滚过月门。右侧水形已分段，反射树影的清晰度和深浅过渡仍有差距 |
| 月门后透出近竹、远树和湿地 | 林中铺出连续石路，两边布置实体竹丛，远处保留原地形与乔木 | 正常镜头能滚到林中。门洞内仍比目标偏灰，远树与天光之间的层次可继续调整 |
| 暖木、灰白墙、偏冷湿石 | 左墙和门墙用两套世界轴向投影和各自的材质实例 | 墙面上部的扫描斑驳收淡。侧看仍可辨认墙脚潮痕与左墙剥落层 |

## 编辑和制作入口

- [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardTarget.blend) 有 Walls、Paving、Woodland 三组。对应 [网格生成脚本](../SourceArt/GateStudy/courtyard_target.py) 与 [Blender 组装脚本](../SourceArt/GateStudy/courtyard_dcc.py)。源网格以米计。考虑 UE 方向和坐标，关卡里的可编辑演员已按同一套基点落位。
- 门前石面使用 MI_GateSlateContact。跟随球心的近接触暗部只在球与地面接近时显现。调试时可比较普通石材实例与该实例在同一球位的效果。
- 侧沟的池面来自同一份石铺地的三角形裁切，高度阈值约 0.22 cm。碰撞来自石铺，不来自水。浅边顶点 Alpha 按水深衰减。UE 的水材质实例与自己的立方体反射位于关卡的 Art 文件夹。
- `Target frame/01 Open masonry` 管墙面与断石，`02 Rain and stone` 管右侧浅水，`03 Woodland beyond the gate` 管门后空间。只调一个组，回固定相机比较受影响范围。默认 `WASD` 滚动，鼠标转镜，`R` 复位。
- Fab 调研中与目标接近的是 Quixel 的日式石墙纹理和有独立几何起伏的苔石墙。当前实拍用自制网格和项目现有扫描贴图。这两项为选型参考。[Stone Wall](https://www.fab.com/listings/34d480ad-182d-452b-a24f-9f71f5493c4f?lang=en) · [Mossy Stone Wall](https://www.fab.com/listings/2c7de1fc-7fe6-4598-90b4-eddf38c0507f)

## 小球构图与门后林地

[小球版 AI 目标图](Evidence/RainGardenTargetConcept-SmallBall.png) · [新版构图与 UE 实拍](Evidence/RainGardenSmallBallComparison.jpg) · [旧审片机位的林地前后对照](Evidence/RainGardenWoodlandSameCamera.jpg)

1. 先用旧机位比较开口里的轮廓。把近处两簇竹子往两侧移，留出能看见林中地面的缺口。近树、远树和叶冠需要各自占据深度，使用同一组模型时，树干与叶冠的缩放和旋转必须一致。远层从 X=4060 cm 起排，让石块和蕨类沿小径两侧落在地形上。
2. 全局曝光固定，在 X=4540 cm、Z=195 cm 放局部雾球，缩放 2.45。径向密度 0.72，指数高度密度 0.42，从门前和穿门后各看一次。门口仍能辨认近树的暗边，远树附着的低对比度随相机移动仍成立。
3. 在 Slate course 对应的 MI_GateSlateContact 打开父材质，顺着 Roughness 找 RainFilmAmount。它在原石材粗糙度基础上增加不均匀的湿润区，参数默认 0.72。回放时看掠射高光是否压住砖缝。当前门口高光过集中，右侧水坑还需要补可辨认的竹影。
4. 新审片机位位于 (1330, 0, 162) cm，Pitch −2°，水平 FOV 59°。球放在 (2110, 0) cm，保持原碰撞体尺寸。新版构图的月门宽度已接近参考，球在图中仍偏大且偏高，屋檐也占了更多画面。用常规游戏镜头看片时，从本机试玩入口进入。

正常时钟下用跟随镜头实测，W 从 X≈923 cm 滚过 X≈2583 cm 的门槛，采样结束时到达 X≈2898 cm。图中第二帧为到门槛时截取。[正常试玩画面](Evidence/RainGardenWoodlandPlaytest.jpg)

## 浅水倒影对照

[1920 × 1080 游戏实拍](Evidence/RainGardenReflectionUE.png) · [同机位水面 A/B](Evidence/RainGardenReflectionCompare.jpg) · [两处移位机位](Evidence/RainGardenReflectionAngles.jpg) · [目标图对照](Evidence/RainGardenReflectionTarget.jpg)

- 镜像相机对着同一座庭园拍摄，眼点从 Z=162 cm 翻到 Z=−161.46 cm，俯仰反向。临时隐藏会从地底遮住视线的铺地、球和水面。打开目标地图后，从 UE Python 控制台运行 [倒影重烘焙脚本](../SourceArt/GateStudy/bake_apron_view.py)。它只保存倒影纹理，并把预览导出到 Saved/GateStudy。
- 右侧水面使用 MI_ApronReflectionView。父材质把镜像图投到世界坐标上，再按相机位置与立方体反射混合，水深继续驱动原有透明度。相机离审片机位 40 cm 后开始淡出，270 cm 后只剩原立方体反射。当前重拍脚本会同步审片相机的镜像位置、方向和 FOV 到材质实例。
- 固定机位下月门前右侧的积水现在有门圈、墙面和局部植被轮廓。两处移位机位检查了过渡两端。侧坑边缘和石缝偏规则，竹影的覆盖仍小。目标图前景铺路的连续湿光、左侧窗下花槽和球的画面比例仍待打磨。

## 左侧木格窗与石花槽

[1920 × 1080 游戏实拍](Evidence/RainGardenNearArchitectureUE.png) · [同机位改造前后](Evidence/RainGardenNearArchitectureBeforeAfter.jpg) · [目标图对照](Evidence/RainGardenNearArchitectureTarget.jpg)

1. 用 [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardNearArchitecture.blend) 分别检查木窗、花槽和阔叶三个集合。窗格、窗台、侧墙和压顶石均有体积，花槽土面略低于压顶。可逐块改动，也可从 [建模脚本](../SourceArt/GateStudy/courtyard_near_architecture.py) 重建 GLB。
2. 在 UE 展开 Target frame/05 Left courtyard architecture。窗组原点在 (1980, −409, −4) cm，花槽原点在 (1680, −262, −1) cm。花槽朝向滚道的边大约在 Y=−256 cm，实体碰撞沿砌体。重排时从正常镜头看窗台、花槽边和石路是否连得上。
3. 石材 UV 按面和实际尺寸展开，顶部、侧面分别取各自平面，避免压顶出现细长拉伸。花槽用现有扫描纹理，底部叠加潮湿暗色和苔色。阔叶的叶片和茎共用顶点色，蕨类沿土面校正落点。近景完成后，重新烘焙审片水面并在同一位置截图验收。
正常放行复测，球从 X≈923 cm 越过 X≈2583 cm 的月门门槛，运行到 X≈2908 cm 结束采样。[窗台和花槽近景实拍](Evidence/RainGardenNearArchitectureDetail.jpg)

## 路边竹石和潮湿石路

[1920 × 1080 游戏实拍](Evidence/RainGardenBambooVergeUE.png) · [同机位前后对比](Evidence/RainGardenBambooVergeBeforeAfter.jpg) · [路边实拍近景](Evidence/RainGardenBambooVergeDetail.jpg) · [目标图对照](Evidence/RainGardenBambooVergeTarget.jpg)

1. 展开 Target frame/06 Right bamboo verge。隐藏旧盆体、土芯和垫层，同时关掉旧盆碰撞。贴地土坡从 (1490, 290, 1) cm 起，沿竹根缓慢起伏。可在 [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardBambooVerge.blend) 改坡面，也可运行 [地形生成脚本](../SourceArt/GateStudy/courtyard_bamboo_verge.py) 重建。右侧用已有扫描苔石、竹和蕨类。按模型包围盒将石脚和根部放到土面，靠滚道的小石块留在两侧。
2. Slate course 使用 MI_GateSlateRainSheen。对照父材质的共享湿润遮罩，它同时调暗 Base Color、降低 Roughness、略微平滑 Normal，并调节 Specular。掠射角只叠加一层很弱的庭园立方体反射。池水继续由独立的浅水材质控制。
3. 用 [立方体烘焙](../SourceArt/GateStudy/bake_reflection.py) 和 [审片水面烘焙](../SourceArt/GateStudy/bake_apron_view.py) 更新环境反射，再检查门前正常跟随视野。当前同机位可看出竹石从盆体变为贴地景观，扫描石偏棕。路面的湿润轮廓有了变化，亮面范围和连续性仍低于目标图。

## 瓷球比例、开敞庭院与慢滚

[1920 × 1080 游戏实拍](Evidence/RainGardenPorcelain50UE.png) · [同机位前后对比](Evidence/RainGardenPorcelain50BeforeAfter.jpg) · [目标图对照](Evidence/RainGardenPorcelain50Target.jpg) · [720p 慢滚实录](Evidence/RainGardenPorcelainSlowRoll.mp4)

- 目标关卡里的 BP_PorcelainRoll 实例由统一缩放 0.64 改为 0.50，出生球心设为 Z=26 cm。缩放同时影响网格和物理球体。审片时固定同一机位，把球放在 X=2080 cm。需要改尺寸时，同步检查湿石材的 PorcelainRadiusCm 和两种水材质实例的 BallRadiusCm，单位都是 cm。
- 收掉审片方向上横跨内院的旧棚架横梁，保留月门自带的瓦檐以及两侧构架。远处天空背景扩展到画幅外，再重烘焙环境立方体和浅水。透过月门和屋顶上方时，都须看不见天空卡片的边界。
- 慢滚视频从 UE 里按固定仿真步长截取每三帧中的一帧，以 20 fps 编码。正常跟随相机由游戏驱动，自动输入用短推和反向制动控速。视频用于检查球纹转动、接地和石缝，通过月门另用正常时钟复测。
视频覆盖约 3.49 m。160 个采样点的平均水平速度为 0.44 m/s，最高 0.65 m/s。球心向下射线测得与路面的距离约 25.0–25.8 cm，和 25 cm 的球体半径一致；多出的 0.8 cm 含路面起伏和物理接触余量。

## 月洞门砌石与门后空气

[1920 × 1080 游戏实拍](Evidence/RainGardenMoonGateUE.png) · [同机位前后](Evidence/RainGardenMoonGateBeforeAfter.jpg) · [石构近景](Evidence/RainGardenMoonGateDetail.jpg) · [目标图对照](Evidence/RainGardenMoonGateTarget.jpg)

- [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardMoonGateMasonry.blend) 中，环形门由 28 块楔形灰石和后退的灰缝底层构成。外半径约 1.99 m，内半径约 1.60 m。门圈沿 X 轴有约 70 cm 的可见厚度。单块有小幅尺寸和倒角差，接缝宽度保留毫米级间隙。[建模脚本](../SourceArt/GateStudy/courtyard_moon_gate_masonry.py)
- 在 Target frame/08 Moon gate masonry 找到石圈、内层和灰墙。可见灰墙按原门洞几何重建，正面和内壁按米展开 UV，材质里三张 PBR 贴图共同读 UV0。门脚的苔色和潮湿线由世界高度调节。原来的墙和门圈碰撞留在 Collision silhouette 子组。正常跟随镜头已从 X≈923 cm 滚过门槛，到 X≈2923 cm。
- 林地局部雾径向密度从 0.72 降到 0.62，高度密度从 0.42 降到 0.34。林中补光后移、降强度，让开口里保留暗树干、地表植被和较浅的远层。室内外修改后都更新了水面与环境立方体反射。

## 灰瓦檐、屋脊与连续天空

[1920 × 1080 游戏实拍](Evidence/RainGardenTileCanopyUE.png) · [同机位前后](Evidence/RainGardenTileCanopyBeforeAfter.jpg) · [仰视瓦檐](Evidence/RainGardenTileCanopyDetail.jpg) · [目标图对照](Evidence/RainGardenTileCanopyTarget.jpg)

- [瓦顶 Blender 原件](../SourceArt/GateStudy/DCC/CourtyardGateTileRoof.blend) 中，前后两坡与脊瓦各自可编辑。下层瓦槽承接重叠的盖瓦，整排采用带厚度的弧截面。UV 按实际长度展开，灰瓦色差来自顶点色和同一份扫描纹理。UE 在 Target frame/09 Tile roof 中保留了底板，并关闭原来突出的瓦楞和装饰碰撞。[瓦顶脚本](../SourceArt/GateStudy/courtyard_gate_roof.py)
- 沿原有树枝位置调整两层冠叶，加入小幅弯折、颜色起伏和双面透光。打开门前与门后机位核对树冠是否连在树干上，尤其留意屋脊外的剪影。[冠叶脚本](../SourceArt/GateStudy/courtyard_canopy.py)
- 用阴天天空穹顶接替远端平板，仰视瓦檐时可看到连续的天色。可以调材质的地平线色和高空色。修改屋顶、树冠或天空后，更新立方体和审片水面两套反射，复拍原机位。地面湿光和右侧积水还须继续对照目标图。

## 湿石掠射高光与重新铺出的浅水

[1920 × 1080 游戏实拍](Evidence/RainGardenApronFilmUE.png) · [同机位前后](Evidence/RainGardenApronFilmBeforeAfter.jpg) · [浅水近景](Evidence/RainGardenApronFilmDetail.jpg) · [目标图对照](Evidence/RainGardenApronFilmTarget.jpg)

- [浅水生成脚本](../SourceArt/GateStudy/courtyard_apron_water.py) 读取现有石路的三角形，用 2.2 cm 间距重建水深网格。只连接没有石面几何、且紧邻湿区的窄砖缝，保留凸起石脊把水分开的关系。水沿平面连过去，石缝可以从浅处看见。道路碰撞继续由原铺地承担。
- 浅水材质的顶点 Alpha 驱动深浅。打开 M_ApronReflectionView 的 Opacity，顺着球体反射覆盖层往上找带 D、F 的深度分支。D 来自水深遮罩，F 为掠射角权重。调深浅时保住两端：水边能透出石面，深处仍能辨认出倒影。
- 先用同机位比较强、中、弱三档镜面光。门后 (2870, 0, 314) cm 的大矩形光源保留 35 cd，Diffuse Scale 为 .07，主要让湿石表面显出大面积柔和反光。强档在实拍里会盖住石纹。控制湿润区的面积和亮度后，再校准水坑与薄水光之间的反差。

## 球底接触遮蔽与竹枝倒影

[1920 × 1080 游戏实拍](Evidence/RainGardenWetContactUE.png) · [接触遮蔽开关对照](Evidence/RainGardenWetContactCompare.jpg) · [竹枝倒影实拍](Evidence/RainGardenApronBambooReflection.jpg) · [新版慢滚实录](Evidence/RainGardenWetApronSlowRoll.mp4)

- 在 M_GateSlateRainSheen 中用球心参数、PorcelainRadiusCm 和路面世界坐标计算接触遮罩。球接近路面时，遮罩只作用于球底一小块石面，同时压低漫反射、减少镜面光与环境补偿，并提高该处粗糙度。球离开路面时遮罩衰减；通过 BallContactOcclusion 在同一位置做开关实拍。
- 右侧新增竹枝来自 [低矮竹枝建模脚本](../SourceArt/GateStudy/courtyard_apron_bamboo.py)。竹竿根部在路肩，向浅水方向斜伸，枝叶直接参加实际场景捕捉。编辑完成后重拍立方体和审片机位两层反射，斜侧试玩机位可看到靠近镜头的竹竿倒影。
本轮慢滚实录为 8 秒、20 fps。160 个采样点的平均速度为 0.44 m/s，最高 0.65 m/s。连续采样的球心到石面距离约 25.0–25.8 cm。正常时钟下另从出生点复测至月门之后。

## 路肩低洼的分布

[1920 × 1080 游戏实拍](Evidence/RainGardenApronBasinUE.png) · [同机位前后](Evidence/RainGardenApronBasinBeforeAfter.jpg) · [侧边浅水近景](Evidence/RainGardenApronBasinDetail.jpg) · [目标图对照](Evidence/RainGardenApronBasinTarget.jpg)

- [低洼重建脚本](../SourceArt/GateStudy/courtyard_apron_basins.py) 在同一套石板排布上制作局部浅洼。BASINS 定义每处的世界坐标中心、长短轴、转角和深度，浅洼轮廓加入小幅不规则变化。最宽的一处靠右，分散的小积水承担过渡。水面由相同的深度网格读取低洼，穿过相邻的窄砖缝。
- 检查几何时，旧版和新版沿滚道中心的 3098 个顶点逐点一致，三角形索引也一致。最明显的石面变化在路肩，旧版与新版局部高度差最大约 5.3 cm。旧碰撞支撑保留给原有路段，最后用正常游戏镜头从出生点复跑月门。
- 最后把底板也改为随洼地下降的连续网格。引擎中的主洼地射线在更换底板后由原来的 Z=0 cm 平面改为命中 Z≈−4.2 cm 的石面。用正常镜头单独从侧边滚过这处积水，球沿下降的石面运动。另一趟从正常出生点实测穿过月门。[侧边入水试玩画面](Evidence/RainGardenApronBasinSidePlay.jpg)

## 最初确认画幅的 77° 审片

[当前 1920 × 1080 游戏实拍](Evidence/RainGardenConfirmedUE.png) · [与最初确认目标对照](Evidence/RainGardenConfirmedTargetCompare.jpg) · [59° 与 77° 机位比较](Evidence/RainGardenCompositionBeforeAfter.jpg)

- 主审片回到近地广角，让整段湿石路和两侧墙廊进入画面。59° 机位作为小球版构图的比较点。两台相机只用于审片，玩家仍使用正常跟随镜头。
- 入口换成与长花槽同一砌法的矮石槽，恢复左侧近处的竹和断石。新增部分在 [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardEntryPlanter.blend) 可逐块调整，也可用 [生成脚本](../SourceArt/GateStudy/courtyard_entry_planter.py) 重建。
- 运行 [审片水面重拍脚本](../SourceArt/GateStudy/bake_apron_view.py) 会保存反射图和镜像投影参数。当前捕捉使用 Z=−128.46 cm 的镜像位置以及 77° 水平视野。改镜头后对照水中竹叶方向。广角实拍中，最近一排石板的拼接线、入口石板的颜色和水面清晰度仍与目标图有差异。

## 门后石径与门前接缝

[AI 目标与 UE 试拍](Evidence/RainGardenWoodlandWalkAITarget.jpg) · [同机位前后对照](Evidence/RainGardenWoodlandWalkBeforeAfter.jpg) · [正常镜头穿门](Evidence/RainGardenWoodlandWalkPlay.jpg) · [接缝慢滚实录](Evidence/RainGardenEntranceJoinSlowRoll.mp4)

1. 先用相同机位分别隐藏铺石、水和填缝网格。近景宽黑条来自 `Mineral joint fill`。这层网格按旧路面高度生成，石板压低后会露出原本被石边盖住的形状。[接缝脚本](../SourceArt/GateStudy/courtyard_runnel_join.py) 读取两段路的实际几何，在 X=1325–1430.1 cm 混合高度、裁掉前段重叠边，并让填缝层逐渐退到后段石板下约 1.8 cm。保留 25 cm 半径的独立碰撞支撑。
2. `Target frame/03 Woodland beyond the gate/Stone walk` 下，石径从 X=2580 cm 起，宽约 2 m、长 26.2 m。沿途用错缝和小倒角表现石板，另设连续的石缝底床碰撞。先铺平门槛接口，再微抬林中石路，避免露出下面的地形。把旧树干与树冠成组平移，再沿道两侧布置既有细竹。[石径建模脚本](../SourceArt/GateStudy/courtyard_woodland_walk.py)
3. 重新烘焙环境立方体和原审片机位的平面倒影。用原 77° 机位检查真实改动，另外试拍 X=1200、Z=192 cm、Pitch −10.8°，把 50 cm 球放在 X=1720 cm。试拍图里球更小、更靠近目标画面位置，正常跟随相机仍沿用可玩设置。新 AI 目标稿的右侧水带更亮、反射竹影更多，左侧建筑、门外天光和石板密度也有差距。

正常时钟下从出生点按 W 穿门，在 X≈45.9 m 开始反向制动，最远到 46.15 m，采样结束仍停在石径上。固定步长慢滚另用于量接缝，正常试玩用来判断路线和镜头。

## 右侧浅水与竹影

[固定机位与斜侧前后对照](Evidence/RainGardenRunoffBeforeAfter.jpg) · [两层倒影诊断](Evidence/RainGardenRunoffReflectionStudy.jpg) · [浅水边缘试玩](Evidence/RainGardenRunoffSidePlay.png)

1. 先只切换反射来源。固定机位提高平面倒影增益能看见墙和叶片。机位向前、向左移动后，平面倒影逐渐淡出，水里主要靠立方体反射看清竹竿与光线。单独隐藏池面可核对下方石色和沟底高度。
2. 用 [浅沟生成脚本](../SourceArt/GateStudy/courtyard_apron_runoff.py) 在原侧边低洼之间加窄而浅的连接。沿路用 12 组采样点定义沟心、宽度和深度，轻微扰动边缘。程序用同一个深度函数生成石面、池面和下方支撑。和旧石路逐点比对，Y≤75 cm 的 11,569 个顶点及三角形索引一致。池面最大连通片沿行进方向从约 1.72 m 延长到 8.45 m。
3. 在 `MI_ApronReflectionView` 调 `RunoffCubeGain`、`PlanarReflectionGain`、`PlanarReflectionWeight`、`RunoffEdgeCoverage`。本轮取 3.35、8.7、0.83、0.80。前两项分别调两套实景捕捉的亮度，第三项限制固定机位的倒影权重，最后一项控制水面遮住石纹的程度。先调雨水里能否辨认竹竿，再检查浅边是否还能看见石缝。修改景物或审片相机后，重拍两套倒影。

固定步长侧线实测，瓷球从 X≈15.1 m 越过湿石路到约 20.7 m。入水段球心最低约 20.9 cm，球心向下射线仍能命中石面。正常时钟下另从出生点滚过月门并在林中制动，最远到约 46.15 m。

## 门后竹林的纵深

[同机位前后与门洞局部](Evidence/RainGardenBambooDepthCompare.jpg) · [穿门与林中画面](Evidence/RainGardenBambooDepthPlay.jpg) · [与最初目标对照](Evidence/RainGardenBambooDepthTarget.jpg)

1. 固定门前相机，先试减雾、关雾和只隐藏旧树。关雾会露出更多枝干，但门洞中间的大树依然遮挡石径。恢复薄雾，把中央的遮挡交给资产排布解决。
2. 运行 [竹林建模脚本](../SourceArt/GateStudy/courtyard_bamboo_depth.py)，制作分开的竹竿和叶片，再生成原树林的外侧网格。竹竿、竹节、枝和叶片都由实体网格构成。可把生成的 GLB 导入 Blender 调整。门后的竹簇沿石径两侧错开。筛掉旧树林中靠内的树，并对树干和树冠使用相同的筛选，保留两侧背景。
3. 在 `Target frame/03 Woodland beyond the gate` 找到竹林和雾球。雾球中心移到 X=5190 cm，径向消光 0.38、高度消光 0.25。保留叶片透光，把天际最亮的区域朝向石路延伸的方向（世界 +X）。林中现有矩形光在 355、675、1025 三档间对比后保留 675。保存后用项目的捕捉脚本重拍立方体与平面倒影。
4. 用门前固定画面看竹林是否给路留出了出口，再用正常镜头进入树林，检查前后竹竿是否有视差、球和石路是否持续可见。

用正常时钟从出生点 X≈9.23 m 滚过门槛，最远到 X≈46.17 m，结束时球停在林中石径上。当前门洞里能看见近叶和远端淡化的竹竿。与目标图相比，远处天光仍偏暗，近景石板的块面、左侧墙根和花槽的体积差异更明显。

## 前景石板的尺寸、板边和湿光

[同机位前后对照](Evidence/RainGardenWornPavingCompare.jpg) · [板边试拍](Evidence/RainGardenWornPavingBevel.jpg) · [新版慢滚实录](Evidence/RainGardenWornPavingSlowRoll.mp4)

1. [铺石脚本](../SourceArt/GateStudy/courtyard_worn_paving.py) 读取入口石板的高度，再从 X=9.48 m 起铺到门槛，保留旧路坡度与右侧浅沟深度。石板宽度约 46–114 cm，常规进深约 41–68 cm。相邻排的侧缝错开，共享边线的微小弯曲，缝底另用下沉的连续网格补齐。导入时沿用石路原点、转角和右侧水面的高度。
2. 先试较宽、较深的磨损边。掠射光会整排勾亮边缘，石面像圆石。改为约 1.9 cm 的窄边，板面起伏压到毫米级。新石板材质的 `SlateFilmVisibility` 为 0.61，`SlateRoughnessFloor` 为 0.35，分别控制掠射湿光和石面最低粗糙度，右侧积水仍由自己的材质控制。对照时优先看球前方的缝、石面中间的纹理，以及水边三处的亮度关系。
3. 新石板、缝底和落叶只负责显示，继续使用已验证的旧路支撑。右侧池面从新石板采样后重建，落叶取各自接触点的石面或水面高度。两套倒影重拍后，按原 77° 镜头看近景，再用正常跟随镜头滚过拼缝和月门。

固定步长的慢滚实录为 8 秒，约 3.50 m，平均水平速度 0.44 m/s。在旧铺地的交界位置，相邻采样的球心高度最大变化约 1.24 mm。正常时钟下再穿过月门，最远到 X≈46.16 m，球停在林中石径上。

## 左侧短石槽、断石和墙脚

[同机位前后与目标](Evidence/RainGardenLeftForecourtCompare.jpg) · [左侧结构近景](Evidence/RainGardenLeftForecourtDetail.jpg)

1. 收起木窗、长花槽和原来垫高的植物。用 [左侧场景建模脚本](../SourceArt/GateStudy/courtyard_left_forecourt.py) 生成石槽、槽内土芯、墙边种植带和三层墙脚。石槽约 3.46 m 长、1.54 m 深，压顶约 63 cm 高。底部压进铺地，土面低于压顶，竹根移到槽端较易看见的位置。
2. 剥落区域按实际门前机位落在槽后墙上。灰泥保留断边厚度，灰缝底低于临空石面，且只填到脱落线。调整破口时，从 `opening` 改位置和轮廓，同时复核灰泥、垫层、石块三个网格。
3. 槽端保留较小的自制断块，加入项目现有岩石扫描作主石。用 `M_WestWallSlateNeutral` 保留扫描法线与粗糙度，单独收掉底色里的黄色。回看 77° 审片机位后，再从正常跟随镜头贴着左肩滚一遍，检查石槽和断石实际挡住的范围。

左肩测试从 X≈14.5 m、Y≈−1.16 m 滚到 X≈21.1 m。离路最近的一条横向射线在可见断块上命中。正常时钟下另从出生点滚至月门外的林中，最远到 X≈46.15 m，随后停在石径上。

## 右侧低石槽与近处浅水

[同机位与目标对照](Evidence/RainGardenRightForecourtCompare.jpg) · [槽体与斜侧水面](Evidence/RainGardenRightForecourtDetail.jpg)

1. 用 [东侧建模脚本](../SourceArt/GateStudy/courtyard_right_forecourt.py) 生成收脚的石槽和石灰围墙。石槽约宽 2.53 m、进深 1.49 m、高 0.48 m，去掉路肩成串的大散石。竹竿的根落在槽内土面，另保留一簇靠墙的细竹。右墙把立柱和花槽连成同一段边界，也给浅水提供了真实的倒影背景。
2. 在 [铺石脚本](../SourceArt/GateStudy/courtyard_worn_paving.py) 调 `east_drainage` 里的浅沟中心、宽度和深度。此轮把有水的近端从 X≈15.30 m 延至约 14.46 m。用同一地形函数更新可见石板、池面、近端碰撞支撑和基础。中线一带 11,625 个支撑顶点逐点保持一致，右侧的 276 个点最多下沉约 3.57 cm。
3. 重烘焙平面与立方体反射，分别看固定视角和转向后的竹影。比较四组亮度和权重后，`PlanarReflectionWeight`、`PlanarReflectionGain`、`RunoffCubeGain`、`RunoffEdgeCoverage` 设为 0.66、13.9、5.0、0.81。固定机位能看见墙和竹竿，斜侧看时保留窄水边和石缝。
4. 用横向射线确认石槽实体在路肩外，然后沿延长后的浅沟滚过一次。实测近处浅沟段球心最低约 22.6 cm，向下射线一直命中，仍能接着向前滚。正常时钟下另穿过月门，在林中石径上停稳。

## 月门来光与林中空气

[同机位来光对照](Evidence/RainGardenGateLightCompare.jpg) · [灯光方案试拍](Evidence/RainGardenGateLightTrial.jpg) · [门槛、斜侧水面与正常镜头](Evidence/RainGardenGateLightDetail.jpg)

1. 固定 77° 机位，先比较倒过来的方向光、门后的矩形光和两者混合。单独增加方向光时，光斑容易移到球前方；单独用很强的矩形光时，门槛附近石纹过亮。最后把矩形光移到 (3130, −117, 318) cm，照向 (2320, 56, 0) cm。光源约 152 × 108 cm、强度 570、衰减半径 1500 cm，开启阴影并将镜面系数保持在 0.12。光源范围和方向先用门洞轮廓定位，再用湿石上的光斑验收。
2. 天空材质的 `GateSkyGain` 只抬高朝向门洞的天际亮部。把它调到 10.2 后，在原来的林中雾体上比较远景薄雾的自发光，最终取线性 RGB (0.94, 0.98, 0.90)。门洞里依然能分辨近处深色的竹叶和更淡的远端竹竿。石板材质的 `SlateBaseTone` 取 0.71，用来收住整体路面亮度。
3. 保存灯光后重拍平面和立方体倒影。比较门洞上缘、门槛处石纹、球底附近与右侧浅水这四处，再从出生点滚过门洞，确认光照变化时球仍然好辨认。

同机位 PNG 的门洞上方采样中位亮度从约 124 升到 218，目标约 232。门洞中部由约 64 升到 137，目标约 159。数值为屏幕 RGB 加权值，范围 0–255。正常时钟下从出生点滚过门槛，最远到 X≈46.15 m，最终停在林中石径上。

## 瓷球的开片与暗面

[同机位釉面前后对比](Evidence/RainGardenCeladonCompare.jpg) · [开片和暗部对照](Evidence/RainGardenCeladonDetail.jpg) · [慢滚实录](Evidence/RainGardenCeladonSlowRoll.mp4)

1. [开片烘焙脚本](../SourceArt/GateStudy/courtyard_celadon_masks.py) 用三维球面采样生成两级细裂纹。导入为线性 RGB 遮罩。R 存局部窑斑，G 存釉厚的起伏，B 存开片强度。通过 50 cm 瓷球的 UV 显示，开片随网格转动。跨 U 首尾列的差值与普通相邻列相近。
2. 在地图专用的 `MI_CourtyardCeladon` 调 `CrazeStrength`，最终取 0.60。暗部轻微提亮由 `CourtyardBounce` 控制，最终取 0.29，实际接到 `Make Material Attributes` 的 Emissive 输入。球体侧面的反照稍强，朝下的球底随法线衰减。对照暗面开关时固定灯光、球位和方向，先看能否读到釉色，再看球底接触阴影是否仍完整。
3. 用固定步长录制慢滚，实测约 3.50 m，累计转动约 2.38 圈，跨缝时相邻采样的球心高差约 1.24 mm。正常跟随镜头另验证从出生点穿过月门并制动。固定截图中，球的暗面采样中位亮度由约 23 升到 40，范围 0–255。

## 月洞门口的竹影

[整帧与原始目标对照](Evidence/RainGardenGateBambooCompare.jpg) · [同机位投影开关](Evidence/RainGardenGateBambooShadowAB.jpg) · [正常镜头过门](Evidence/RainGardenGateBambooPlay.jpg)

1. [门边竹林建模脚本](../SourceArt/GateStudy/courtyard_gate_bamboo.py) 把八根竹竿和叶片拆成两个网格。最近的竹根与路线中心相距约 1.36 m。靠门的两根在上部往开口内倾，反向延长光源到竹竿的直线，就能预估影子落在哪几排石板上。调整后的演员放在 `Target frame/10 Light through the moon gate/Gate bamboo`，枝、叶都参与投影。
2. 对比宽、中、窄三种矩形光尺寸后，保留 34 × 29 cm 的光源。保持光源位置，在同一机位切换两个网格的 `Cast Shadow`，门槛左侧会出现竹竿和枝叶的断续投影，右侧浅水继续能映出门后的来光。
3. 新增景物后重烘焙立方体与平面倒影。用固定镜头比影子，再用正常跟随镜头看瓷球经过明暗交界时，球和湿石纹理是否持续可见。

正常时钟下从出生点滚过月门，最远到 X≈46.16 m，最后停在竹林石径上。投影开关对照中的细影集中在门槛近端与左半幅石路，仍比参考更软。右侧湿光的部分区域偏白，竹影在亮倒影上的细节还有差距。

## 右侧浅水与目标机位

[AI 目标、UE 新构图与同机位前后](Evidence/RainGardenFinalArtMatchCompare.jpg) · [浅水局部与正常跟随镜头](Evidence/RainGardenFinalArtMatchDetail.jpg)

1. 复拍材质时先锁相机位置 (1200, 0, 129) cm、Pitch −9.6°、水平 FOV 77° 和球心 (1645, 0, 26.2) cm。先切浅水演员的可见性，再分别切 `ShowFlag.Specular` 和 `ShowFlag.ReflectionEnvironment`，每次截图后恢复。关镜面时白斑退去，单独切反射环境时仍在。两张捕捉图混合的高光压缩只能轻微改善，浅水材质的直接镜面响应是这处白斑的主要来源。
2. 在 `M_ApronReflectionView` 的 Specular 输入乘一个标量 `ApronDirectSpecular`。在 `MI_ApronReflectionView` 里用 1.00、0.48、0.12 和 0.00 对照，保留 0.12。捕捉图的亮部经 `ApronHighlightKnee` 0.77 与 `ApronHighlightCompression` 1.47 平滑压缩，薄水的 `RunoffEdgeCoverage` 和 `ApronSurfaceBreakup` 取 0.78 和 0.65。后者用世界坐标和旧深度遮罩让湿石从浅水里透出。镜面变化仅作用在这个浅水实例，光源、石路与球体保持原有设置。
3. 同机位右侧白斑选区 (1120, 500) 至 (1280, 550) 的屏幕亮度中位值从 187 降到 129，范围 0–255。另抬高审片镜头并将球沿路向前放 90 cm，画面上球更小、更接近 AI 目标构图。正常跟随镜头从 X≈9.23 m 穿过月门，到达 X≈46.17 m 后制动，最终采样 X≈45.47 m、纵向速度约 −4.1 cm/s。

对照目标图仍可见三处差距。近景石板边缝比目标宽、受光更均匀。右侧浅水退去白斑后，细竹影仍偏弱。门后石路比参考亮，后层树冠细节偏少。

## 近景铺石的板缝与湿度

[目标图及同机位前后对照](Evidence/RainGardenNearSlateCompare.jpg) · [普通跟随镜头慢滚](Evidence/RainGardenNearSlateSlowRoll.mp4)

1. 先锁主审片相机与球位。放大球底下方的三排板缝，分别看开口宽度、缺角和缝底高度。[铺石脚本](../SourceArt/GateStudy/courtyard_worn_paving.py) 的 `close_joint_weight` 将调整限制在近段路面，并在右侧浅水前渐退。在权重为 1 的区域，将板缝边缘的原始间距缩减 48%，缺角幅度缩减 60%，缝底抬高 10 mm。运行 `stones(grade_sampler())` 与 `joints(grade_sampler())` 重建两份可见网格，重导入 `RightForecourt` 下同名静态网格。检查演员沿用 `NoCollision`，支撑仍由原碰撞网格负责。
2. 在 `M_WornSlateRain` 中，从世界坐标取湿度变化，接在原 Roughness 与 Normal 输出前。打开 `MI_WornSlateRain`，在主机位和右斜机位比较湿度强弱，确认湿石仍读得到纹理。当前 `SlateDampContrast` 取 0.28，`SlateWornRelief` 取 0.80。这个调整改变近处石板的粗糙度与法线，右侧积水仍使用原来的裁切水面。
3. 重拍相同球位与镜头，再从普通跟随镜头慢滚。此轮固定步长下行进约 3.50 m，绕主要滚动轴约 2.38 圈，160 次向下采样均命中碰撞面。相邻采样球心最大高差约 1.89 mm，记录与上次铺石版逐项一致。慢滚结束后继续向前越过月门。

目标图里的石板还更宽长，近处湿光也更连续。当前画面仍能看到较密的横缝和偏斜向的扫描纹理。

## 月门后的树冠与林中石径

[整帧与同机位门洞局部](Evidence/RainGardenWoodlandCrownCompare.jpg) · [林地同机位前后与穿门实拍](Evidence/RainGardenWoodlandCrownPlay.jpg)

1. 在固定机位先分清三个深度。近处门边竹竿构成边框，中间留出石径，远层再补枝叶。[宽叶林建模脚本](../SourceArt/GateStudy/courtyard_woodland_crowns.py) 输出枝干与叶片两个 GLB，可在 Blender 里分别查看。12 棵树与 12 组低灌木分布在道路两侧和尽端，根部从共享基点 X=36.00 m 布置。UE 在 `Target frame/03 Woodland beyond the gate/Broadleaf crowns` 下分开挂载两份网格。两份网格的碰撞均关闭。
2. 给 `Woodland wet slate` 使用专用实例 `MI_WoodlandStone`。调整 `WoodlandSkySheen` 0.32、`WoodlandRoughnessFloor` 0.46、`WoodlandDirectSpecular` 0.30 和 `WoodlandStoneTone` 0.79。缝底和石面分开看。`Woodland stone joint bed` 的新实例对应取 0.11、0.68、0.11 和 0.64，缝底碰撞保持开启。关掉树冠单独验证石板，避免把材质变化误认成新增树影。
3. 在 `Distant woodland air` 对比五档雾光后，保留径向消光 0.27、高度消光 0.16、雾自发光线性 RGB (0.72, 0.75, 0.6825)。保存地图后重烘焙浅水平面和立方体反射。用原机位、林中机位和普通跟随镜头复拍。门洞内局部采样的石径中位亮度由 167 降到 140，远层背景由 138 降到 90，范围 0–255。
4. 用正常时钟从出生点滚过月门，最远到 X≈46.16 m，最终采样速度约 −4.5 cm/s。穿门和林中截图里，路缘、瓷球与前进方向均可辨认。门洞左侧斜竹仍比目标更粗、更突出，近处草土交界也比目标生硬。

## 门洞竹姿与土质路肩

[目标与同机位门洞对照](Evidence/RainGardenSillCompare.jpg) · [门槛前后及正常跟随镜头](Evidence/RainGardenSillPlay.jpg)

1. 固定正面机位，临时隐藏 `Gate bamboo culms` 和 `Gate bamboo leaf sprays`，判断遮挡来自哪组竹子。[门边竹林脚本](../SourceArt/GateStudy/courtyard_gate_bamboo.py) 将前两根的顶部横向偏移从 1.42、1.61 m 逐一收至 0.66、0.75 m，并收细竹竿。将竹竿和叶喷重导入原有两个静态网格，两者继续参与投影。保存后用主机位同时检查门洞视线和门槛竹影。
2. 用低位镜头看门后两侧与树林旧地形的交界。[路肩脚本](../SourceArt/GateStudy/courtyard_woodland_verge.py) 按现有林径的中心和坡度定位内沿，向外覆盖两侧露出的灰色底板，沿行进方向与旧地形混合。灰色底板与林径缝底继续提供原有碰撞。新土面与碎石挂在 `Target frame/03 Woodland beyond the gate/Sill and loam verge`，均关闭碰撞。
3. 复用林地土壤的贴图，`M_WoodlandSillLoam` 的颜色乘线性 RGB (0.64, 0.72, 0.63)，再按土面高度布置六簇小蕨。更新平面和立方体倒影，用同机位检查底板露出范围，然后切回正常跟随镜头滚过月门。

这轮解决了穿门近看时明显的灰色底板露出。与目标图相比，门圈和左侧墙面的明暗反差还是偏大，近景石路的湿反射仍偏碎。

## 球前湿石的掠射高光

[目标图、同机位前后和近景放大](Evidence/RainGardenSlateRunoffCompare.jpg) · [侧机位与慢滚画面](Evidence/RainGardenSlateRunoffPlay.jpg) · [慢滚实录](Evidence/RainGardenSlateRunoffSlowRoll.mp4)

1. 先锁主审片相机，把球位、门槛和球右侧湿光放在同一张图上比较。近处的湿膜沿铺地延伸，右侧池面有单独的网格和材质。允许近景湿膜对观察角度有不同的响应，再从偏离中线的相机检查。
2. 在 `M_WornSlateRain` 的 Emissive 上游找到原本混合天光和捕捉图的 Custom 节点。在原分支叠加湿膜项。沿世界坐标 X 混合前后端，沿 Y 用开口位置和湿区中心控制宽度。用从相机经石面反射的方向估算可见高光，再用石面的反射向量、原湿度与两级插值噪声打散。湿膜乘原球底接触遮罩，灯光和右侧积水继续采用原设置。
3. 在 `MI_WornSlateRain` 试不同的 `SlateRunoffStrength` 和 `SlateRunoffWidth`，保留 2.45 和 53 cm。第一轮周期性条纹在高增益下出现格状重复，改用两档空间尺度的非周期采样后再对照。正面能看到球旁的窄湿带，斜侧的亮部随角度衰减。
4. 从普通跟随镜头慢滚 8 秒。160 次接触采样均命中，运动记录与近景铺石版逐项一致。继续向前通过月洞门。固定实拍中的湿光轮廓比 AI 目标更软，近处扫描石纹和板块比例仍有差距。

同机位实拍中，球右下方湿区的亮度中位值由 84 升至 124，紧邻的石面由 88 升至 91。AI 目标图在对应开口和球位下的两处采样分别为 123 和 84。数值为屏幕亮度，范围 0–255，只用于比较这两处石面。

## 月门石圈与灰泥立面

[目标图和 UE 同机位前后](Evidence/RainGardenFacadeCompare.jpg) · [两处斜看与正常穿门](Evidence/RainGardenFacadePlay.jpg)

1. 先只调整 `Plaster bounce`，在 380 和 720 两档之间比较石圈、暗灰泥与球的明暗。最终把矩形光放在 (1920, 98, 335) cm，照向 (2580, −92, 183) cm，尺寸 370 × 260 cm，强度 455。把 `Gate plaster graze` 放在 (1455, 15, 355) cm，照向 (1560, −419, 174) cm，尺寸 49 × 45 cm，强度 210。两灯关闭镜面响应并开启投影。左侧原有天光补光强度取 183。
2. 在 `M_WestWallLimeNeutral` 和 `M_MoonGateLimePlaster` 的 Base Color 末端压低扫描色差，顶部向中性灰泥色过渡，墙脚继续由原来的湿度分支控制。两处 `LimeToneBlend` 分别取 0.18 和 0.17。复拍左斜机位确认剥落边缘、墙脚泥痕和石块厚度都能读出来。
3. 复拍门洞、球和近景湿石。此次固定画面上，门圈选区亮度中位值从 27 升到 62，侧墙选区从 85 升到 117，前景湿亮区从 124 降到 99。范围 0–255。另试 3.20–4.65 档湿膜增益，较高增益开始压住细纹，保留 2.45。重新烘焙平面与立方体反射后，用正常镜头从出生点穿过月门并制动，最远到 X≈46.17 m。

墙面竹叶的投影仍弱，开关投影对照只能在左斜角见到小范围变化，主机位的变化接近重复截图本身的波动。参考图还有更清楚的叶影，露石的剥落轮廓也比当前更自然。

## 左墙断灰与竹叶投影

[整帧和左墙对照](Evidence/RainGardenWestWallCompare.jpg) · [竹影开关](Evidence/RainGardenWestWallShadow.jpg) · [左斜机位与正常穿门](Evidence/RainGardenWestWallPlay.jpg)

1. 在[左庭建模脚本](../SourceArt/GateStudy/courtyard_left_forecourt.py) 的 `SCAR_X` 和 `SCAR_HEIGHT` 标出剥落口的几段高低。先画中尺度的断口，再添加小幅折线以保留灰泥碎边。把灰泥断面、后方灰浆和较短的露石分开输出，重新导入 `LeftForecourt` 同名网格。三层仍以 (1170, −425, 0) cm 为基点，使用原墙体碰撞。
2. 保持门圈的矩形补光。在 `Gate plaster graze` 把来光移到 (1380, −112, 345) cm，照向 (1640, −424, 162) cm。尺寸取 16 × 13 cm，强度 550，左墙原补光强度降到 120。用实体竹竿和叶片截住这束光。先比宽光、窄光和位置变化，再保持光源不动，依次开、关、开三组竹子的投影。
3. 左侧近景重复拍摄时，竹影关掉后灰泥上的枝叶轮廓退去，再开启后重新出现。固定主机位的竹影仍靠画面左缘。更新两套倒影后从出生点滚过门洞，最远到 X≈46.17 m，并在林中制动。

改后露石区域比上一版更低，灰泥外沿的厚度更容易读到。距目标仍有两处明显差异。砖石正面的颗粒和色差偏弱，主机位下竹影仍比目标更窄，近处竹叶也偏亮。

## 近段宽板与细颗粒

[目标图与同机位前后](Evidence/RainGardenBroadPavingCompare.jpg) · [斜侧、慢滚与浅水侧线](Evidence/RainGardenBroadPavingPlay.jpg) · [慢滚实录](Evidence/RainGardenBroadPavingSlowRoll.mp4)

1. 在[铺石脚本](../SourceArt/GateStudy/courtyard_worn_paving.py) 用 `course_scale` 从前景到门槛渐变板块尺寸。近段普通石板的宽度范围为 0.79–1.58 m、进深范围为 0.67–1.02 m，门槛前逐渐回到原尺寸。轻转每块近景板的 UV，让扫描纹理的条痕方向有变化。按板面重新生成积水和落叶。两份碰撞源网格重建前后的哈希一致。
2. 近地斜看时，先降低扫描法线中方向性过强的条纹，再比较两级细颗粒。`MI_WornSlateRain` 的 `SlateScanRidgeWeight` 取 0.56，`SlateFineGrain` 取 0.23。宽板、浅水和落叶重导入 `RightForecourt`，重烘焙两套倒影。积水网格的水平面积从约 7.76 m² 变为约 7.73 m²。
3. 中线慢滚约 3.50 m，160 次接触查询均命中，固定步长下的运动记录与上一版本逐项一致，随后继续穿过月门。浅水侧线从 X≈14.20 m 到约 19.40 m，62 次向下查询均命中，球心最低约 20.9 cm。

新板块在截图中更接近目标尺度。正常跟随镜头下，细颗粒在局部掠光里仍略显均匀。右侧池面有倒影，亮度和竹枝反射的清晰度仍低于目标参考。

## 右侧浅水的断续天空高光

[与目标图及同机位前后](Evidence/RainGardenBrokenSkyCompare.jpg) · [斜侧机位与通过浅水](Evidence/RainGardenBrokenSkyPlay.jpg)

1. 从 `M_ApronReflectionView` 的 Emissive 分支找到混合平面与立方体捕捉图的 Custom 节点。用同一捕捉图的较高 Mip 对局部做软参考，取它与当前滤波结果的差值增强竹枝细节。提升暗中间调时按世界位置在中远段逐渐减弱。`ApronCaptureLift` 取 0.36，`ApronCaptureDetail` 取 0.58。
2. 原倒影和补入的天空高光使用各自的亮度压缩。由水面世界位置、反射方向和不规则分片控制补光，只在右侧近处几段浅水内出现。令捕捉亮度参与天空高光的分布，竹竿与屋檐继续从原捕捉中读取。`ApronSkyOpeningGain` 在 8、12、18 和 25 的试拍之间取 16，保留原直接镜面系数 0.12。水面深度遮罩与碰撞支撑保持原设置。
3. 用相同的主机位和斜侧机位复拍。右侧两个固定选区的屏幕亮度中位值由 50、15 升至 70、37，AI 目标同画幅对应位置为 69、58，范围 0–255。浅水侧线复测 62 次向下查询均命中，轨迹与上一版逐项一致。正常跟随镜头另从出生点过门，进入林中后制动。

最靠近镜头的水面仍偏暗，斜看时天光边缘比目标更软，竹枝倒影的细节仍有差距。

## 左边花槽与支撑断石

[目标图和同机位前后](Evidence/RainGardenLeaningSlateCompare.jpg) · [材质诊断、左肩试玩及穿门](Evidence/RainGardenLeaningSlatePlay.jpg)

1. 在 [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardLeaningSlate.blend) 可分开检查花槽、主断石和支撑碎块。主石高边靠住槽端，低边贴到铺地，断面做成厚薄不同的层。[断石脚本](../SourceArt/GateStudy/courtyard_leaning_slate.py) 输出两个 GLB，以 (1660, −240, 0) cm 导入 UE，保留实体碰撞。[花槽脚本](../SourceArt/GateStudy/courtyard_left_forecourt.py) 收窄道路一侧压顶的挑口，减小槽身上方的宽黑影。
2. 近景如果出现黑块，先切动态阴影与光照再比较。试拍中的黑块在关闭光照后仍可见，来自旧岩石扫描图集的空白区。`M_TroughAndFractureStone` 使用可平铺的 `StoneAlbedo`、`StoneGrain` 和 `StoneMicroRough`。底色沿世界三轴混合，断面层理与槽脚潮湿用各自的材质遮罩。花槽和断石保留分开的材质实例。
3. 重烘焙两套倒影。左肩按 W 从 X≈14.53 m 行至约 21.11 m，78 次向下查询均命中。正常镜头另从出生点滚过月门，进入林中并制动。

新主石的斜面能从跟随镜头读到，仍比参考中的石头规整。槽面偏亮，槽脚苔藓与碎屑也比参考弱。

## 槽脚苔藓与贴地落叶

[目标图与同机位前后](Evidence/RainGardenTroughAgingCompare.jpg) · [槽脚近拍和左肩试玩](Evidence/RainGardenTroughAgingPlay.jpg)

1. 用[槽脚布置脚本](../SourceArt/GateStudy/courtyard_trough_aging.py) 读取当前铺石网格高度。苔藓分布贴着道路一侧的槽底，在槽端和断石旁加密。每团共用边缘顶点，中心略高，边缘颜色压暗。沿槽脚贴墙的苔藓收在底边约 6 cm 范围内。重建时先检查侧看有无浮离墙面的硬片。
2. 落叶沿窝角和石缝分组，用原来的落叶贴地工具对当前石板取样。新演员 `Moss along the damp trough foot` 和 `Bamboo leaves caught at the trough and slate` 都关闭碰撞。把花槽材料的 `CourtyardStoneTint` 改为线性 RGB (0.79, 0.85, 0.92)，断石取 (0.89, 0.96, 1.04)。重新烘焙两套水面反射。
3. 用 77° 主机位和左侧低机位拍前后，再从正常跟随镜头跑左肩和过门路线。左肩 78 次向下查询均命中，固定步长记录与上一版逐项一致。贴地落叶和苔藓在斜侧更清楚，主机位里主要读到槽脚边缘的细暗线。

目标图的断石表面仍更破碎，槽脚植被也更细密。当前苔藓在近拍可辨，局部还能看到独立的几何边缘。

## 月门灰瓦与檐上天光

[目标图与同机位前后](Evidence/RainGardenEaveCompare.jpg) · [UE 主机位原图](Evidence/RainGardenEaveUE.png) · [正常跟随镜头过门](Evidence/RainGardenEavePlay.jpg)

1. 在 `L_RainGardenTarget` 的世界大纲里找到 `Target frame/09 Tile roof`。保留 X = 2320 cm 的一道横梁，把高度由 444 cm 调到 434 cm，隐藏 X = 2470 cm 的第二道。月门瓦组 `Layered clay tiles and ridge caps` 的 Z 缩放取 1.26，Z 位移取 −95.16 cm，以屋面低檐约 366 cm 为支点抬起屋脊。整组往上移会露出低檐下方原先被盖住的暗面，可先用侧机位验证瓦组与木檩是否接上。
2. 在灰瓦网格上启用光照通道 0 和 1。把矩形灯 `Overcast sky grazing the grey clay tiles` 放在 (2210, −64, 585) cm，朝向 (2580, 0, 385) cm，只勾选通道 1。光源宽高取 650 × 225 cm，衰减距离 570 cm，镜面系数 0.35。先用同一张游戏机位比较 0、720、1440、2500 四档，最终随面光的尺寸与位置一并调整，强度取 860。验收时看瓦沟是否保留暗部，也看月门内部与前景石面是否出现新的亮斑。
3. 在天空材质 `M_CourtyardOvercastSky` 的自发光 Custom 节点中，给树林方向额外的天光乘上 `1. - .945 * smoothstep(.111, .164, d.z) * (1. - smoothstep(.195, .242, d.z))`。这个渐变收住屋脊仰角处原有的亮度峰值。修改后重新烘焙环境立方体与平面水面捕捉，再从主机位、池侧和正常跟随镜头拍摄。

同一机位下，檐缝选区的屏幕亮度第 90 百分位从 229 降至 105，瓦面选区从 46 升至 96，AI 目标对应值为 73 和 95。门洞选区的亮度中位值仍约 66，目标约 151。中线石路的中位值由约 89 降至 85，反射还需在前景独立打磨。正常跟随镜头下从出生点滚过月门，在 X≈45.96 m 反向制动，释放后继续记录 6 秒，最后仍有约 0.17 m/s 的前向缓移。

## 门后逆光与球前湿石

[目标图与同机位前后](Evidence/RainGardenCanopyLightCompare.jpg) · [UE 主机位原图](Evidence/RainGardenCanopyLightUE.png) · [正常跟随镜头过门](Evidence/RainGardenCanopyLightPlay.jpg) · [8 秒慢滚实录](Evidence/RainGardenCanopyLightSlowRoll.mp4)

1. 固定主审片机位，再在林地 X = 3720 cm 设第二个审片位置。先分别看雾体和面光。加雾后门洞中间由暗转亮，过量时中央林道尽头融成一整片灰白。把原有 `Distant woodland air` 的中心前移到 (4645, 0, 113) cm，均匀缩放设 2.72，径向和高度消光分别取 0.275、0.23，高度偏移 0.08、衰减 2.35，自发光线性 RGB 取 (1.315, 1.37, 1.219)。
2. 把 `Diffuse skylight above the woodland clearing` 移到 (4650, −76, 460) cm，朝向 (3860, 25, 70) cm。矩形光源宽高 580 × 390 cm，衰减距离 1570 cm，强度 795，镜面系数 0.03。对比穿门前后，近处竹竿要保留剪影，林道沿途仍能分辨路面与泥地。
3. 在 `MI_WornSlateRain` 把 `SlateRunoffStrength` 从 2.45 提到 3.48，`SlateRunoffWidth` 从 53 调到 56 cm。用球前选区看石缝与接触暗部，再从斜侧检查亮带是否随着观察方向衰减。随后重烘焙环境立方体和平面积水捕捉。
4. 主机位中线湿石选区亮度中位值从 85 升到 92，AI 目标为 94。门洞选区中位值从 55 升到 139，AI 目标为 114。范围为 0–255。新版中央雾面仍偏平，远树枝层的可辨性低于目标。右侧水面的细亮倒影和前景高光上限也仍低于目标。
5. 正常跟随镜头滚过月门，在竹径制动，最远到 X≈46.19 m，采样结束时前向速度为 0。另用同一套固定步长输入慢滚 3.50 m，160 次接触查询均命中，整条运动记录与此前的宽板版本逐项一致。8 秒录像由该次 UE 游戏画面按 20 帧每秒连续导出。

## 月门中远层树列

[目标图与同机位前后](Evidence/RainGardenSaplingGroveCompare.jpg) · [主机位原图](Evidence/RainGardenSaplingGroveUE.png) · [过门与林道机位](Evidence/RainGardenSaplingGrovePlay.jpg)

1. 在 [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardGroveSaplings.blend) 分开编辑 Branches 和 Leaves。要重建网格时运行 [树列脚本](../SourceArt/GateStudy/courtyard_grove_saplings.py)，它复用现有树冠生成器，并为七棵树分别设置距离、横向偏移、高度、冠幅和树干半径。树根落在道路两边，冠幅错开。输出的两份 GLB 共用原点，方便在 UE 中同时移动枝干和树叶。
2. 在 UE 的 `Target frame/03 Woodland beyond the gate/Sapling grove` 下，把枝干和叶冠两组放到 (4390, 0, 3) cm，枝干沿用林中杆材质，叶冠沿用原双面叶材质。两组关闭碰撞。门外低机位先看剪影，过门后再看根部与道路边线。
3. 把 `Distant woodland air` 移到 (4925, 0, 117) cm，均匀缩放 2.48，径向和高度消光取 0.215 和 0.176，自发光线性 RGB 取 (1.07, 1.12, 1.01)。给后排叶冠加一盏低强度矩形面光 `Soft canopy bounce on the far saplings`。位置 (4190, −36, 495) cm，目标 (4920, 11, 155) cm，宽高 720 × 390 cm，衰减距离 1260 cm，强度 375，镜面系数 0。更新两套水面捕捉。
4. 主机位门洞固定选区亮度中位值从 139 降至 101，AI 目标约 114。门洞上部能看到后排叶冠，下半部的远树仍弱于目标。记录同机位的湿石中位值由 92 变为 93。正常跟随镜头从入口穿门，进入新树列后到达 X≈50.36 m。沿林道左、中、右三条线做 48 次向下查询，全部命中地面。

## 右侧浅水的镜像遮挡与采样

[目标图与同机位前后](Evidence/RainGardenCleanApronCompare.jpg) · [镜像源图前后对比](Evidence/RainGardenApronMirrorSource.jpg) · [斜侧、低机位与浅水边试玩](Evidence/RainGardenCleanApronPlay.jpg)

1. 先打开 `Saved/GateStudy/ApronReflectionView.png` 看镜像源图。原图有穿过月门、竹竿和墙面的横黑线。镜像相机在水面下方，原先仅以包围盒最高处低于 7 cm 判定地面，部分石板的倒角高于这条界线，镜像相机拍进了它们的底面和接缝。
2. 在目标关卡运行[镜像捕捉脚本](../SourceArt/GateStudy/bake_apron_view.py)。把连续的铺石、缝底、路基与林地地表加入镜像相机的排除集合。只改捕捉的隐藏项，游戏里道路仍可见、可滚。看新导出的源图确认横线消失，同时检查墙体、檐口和竹竿仍在。
3. 在 `M_ApronReflectionView` 的捕捉混合节点里，用 `ApronPlanarMip` 控制平面反射的基础采样级别，默认值 0.8。在 `MI_ApronReflectionView` 取 0.37，`ApronCaptureDetail` 取 0.72，`ApronCaptureLift` 取 0.44，`PlanarReflectionWeight` 取 0.64，`ApronSkyOpeningGain` 取 20，`RunoffCubeGain` 取 5.45。曾试把立方体探针移到浅水边。斜侧更亮，但竹影更弱，因此使用原有的移动视角立方体。
4. 主机位右侧浅水和周围石面的固定选区，屏幕亮度第 90 百分位从 51 升到 55，AI 目标为 108，范围 0–255。效果改善主要在镜像源图，游戏里的竹影仍偏暗、偏软。侧线在 X≈14.20–19.40 m 记录 62 次向下查询，全部命中，运动数据与此前浅水侧线一致。正常镜头另从出生点滚过月门并在林径制动。

## 月门门槛的两处来光

[目标图与同机位前后](Evidence/RainGardenThresholdDaylightCompare.jpg) · [门槛近拍与正常过门](Evidence/RainGardenThresholdDaylightPlay.jpg) · [本版慢滚实录](Evidence/RainGardenThresholdDaylightSlowRoll.mp4)

1. 锁定主审片机位和门槛机位。先只动 `Sky opening reflected in the wet stone` 的位置、尺寸和强度，再在同一球位比较单灯和双灯。单灯向侧后方移动后，门槛处的高光更亮，但全部落在一条窄线上。加入第二处来光，让亮区向门洞内另一侧延伸。
2. 在 `Target frame/10 Light through the moon gate` 中，主矩形灯位于 (3260, 107, 337) cm，照向 (2110, −52, 0) cm，尺寸 61 × 45 cm，强度 1160，镜面系数 0.085。辅助矩形灯 `Second canopy opening over the moon gate sill` 位于 (3190, −155, 340) cm，照向 (2220, 42, 0) cm，尺寸 39 × 35 cm，强度 460，镜面系数 0.025。两盏灯的衰减距离均为 1850 cm，开启投影。验证石缝在亮斑里依然可见。
3. 球前的 `MI_WornSlateRain` 将 `SlateRunoffStrength` 调为 4.05，`SlateRunoffWidth` 调为 54 cm。保留原接触暗部控制。灯光和湿石修改完成后，用同一套审片机位重拍平面与立方体反射。
4. 门槛选区的屏幕亮度第 90 百分位从 127 升至 153，AI 目标约 177。球前湿石选区同一指标从 121 升至 126，AI 目标约 154。新版门槛的亮部更容易指向月门，前景高光和目标图里横跨石缝的清晰枝影还有差距。
5. 正常跟随镜头从出生点越过月门，在林径制动，最远到 X≈46.19 m，结束时前向速度为 0。另从入口慢滚约 3.50 m，160 次地面接触查询均命中，固定步长的坐标与速度和此前宽石板测试逐项一致。实录按连续的 160 张 UE 游戏截图在 20 帧每秒导出。

## 灰泥墙上的实体竹影

[目标图与同机位前后](Evidence/RainGardenWestBambooCompare.jpg) · [斜侧投影开关](Evidence/RainGardenWestBambooShadow.jpg) · [左肩与过门试玩](Evidence/RainGardenWestBambooPlay.jpg)

1. 运行[墙边竹子脚本](../SourceArt/GateStudy/courtyard_west_wall_bamboo.py)，用四组根位、高度、倾斜和杆径生成竹干与叶片两份 GLB。两份网格可分别导入 Blender 检查枝叶和杆节。UE 中在 `Target frame/05 Left courtyard architecture/Wall bamboo` 把两者放在 (1684, −384, 17) cm，偏航 18°，缩放 (0.87, 0.87, 0.95)，关闭碰撞，开启投影。
2. 保留原 `Gate plaster graze` 作为庭院补光。另加 `Canopy light on the west plaster`，位置 (1795, 104, 446) cm，照向 (1885, −424, 178) cm，矩形光源 28 × 21 cm，强度 1150，衰减距离 1060 cm。关闭镜面响应，开启投影。该灯仅启用光照通道 2。剥落灰泥、露石、后方灰浆和墙边参加投影的竹子同时启用原通道和通道 2。
3. 灯位测试里，高位的强光会照白整段墙。把原灯改成墙面专用光时，球和花槽在整帧里明显发暗。用单独的墙面灯加光后，从正常机位再次检查球、石板和花槽。固定斜侧机位按开、关、开切换新竹网格的投影，最后重烘焙两套反射。
4. 同机位左侧灰泥固定选区的屏幕亮度中位值由 54 升到 83，AI 目标约 97。亮部局部偏白，墙影主要在靠近新竹的区域读得清楚，主机位里的叶影还比参考集中。左肩固定步长测试从 X≈14.53 m 至 X≈21.11 m，78 次向下查询均命中，运动记录与旧版逐项一致。正常跟随镜头另从出生点滚过月门，在林道制动。

## 球前石面的湿膜与粗糙度

[目标图与同机位前后](Evidence/RainGardenWetStonePocketsCompare.jpg) · [近地与斜侧机位](Evidence/RainGardenWetStonePocketsDetail.jpg) · [本版慢滚实录](Evidence/RainGardenWetStonePocketsSlowRoll.mp4)

1. 在 `M_WornSlateRain` 找到共享的雨水遮罩 Custom 节点。它用世界位置生成三档噪声，分别决定湿区的大形、斑边和细颗粒。把石板顶点色 G 中的潮湿量混入湿区判断，再按位置从球前近段过渡到门槛。细颗粒在远距离按屏幕采样密度淡出。设置 `SlatePatchResponse` 为 0 可在同一机位对照上一版响应。
2. 在 Roughness 分支以同一遮罩混合干区和湿区。干区在原粗糙度上加 0.055，起伏较低的湿区减 0.115，分别限制到 0.76 和 0.23。Base Color 分支仅将近段石面轻微调整为冷灰，水膜较足的位置略深。Emissive 的原有湿膜亮带乘上同一遮罩，让亮斑集中到局部，并沿用球底接触暗部。
3. `MI_WornSlateRain` 最终取 `SlatePatchResponse` 0.73、`SlateRunoffStrength` 4.40、`SlateScanRidgeWeight` 0.52、`SlateFineGrain` 0.25。强档在主机位会出现硬亮斑，斜看也容易显出程序纹理。锁主机位、斜机位和低机位复拍，再重烘焙两套水面反射。

固定球前选区的最亮部分上升，第 98 百分位由 144 到 155，目标约 183。中位值由 97 降到 84，目标约 94。新版更容易看到干湿交界，大片暗区略深，右侧竹影仍偏暗。参数先用固定视角选，再回实际慢滚观察石纹和球底暗部。

本版从入口慢滚约 3.50 m，160 次向下查询均命中。固定步长运动记录与之前的宽石板测试逐项一致。录像按 20 帧每秒导出连续 160 张 UE 游戏截图。正常跟随镜头另从出生点滚过月门进入林道，最远到 X≈46.15 m，结束时前向速度为 0。

## 青灰釉面的局部高光

[目标图与同机位前后](Evidence/RainGardenCalmCeladonCompare.jpg) · [球面近拍对照](Evidence/RainGardenCalmCeladonDetail.jpg) · [本版慢滚实录](Evidence/RainGardenCalmCeladonSlowRoll.mp4)

1. 在 `M_CourtyardCeladon` 保留球面 UV 及原窑斑、釉厚、开片遮罩。在 Base Color 的 Custom 节点里，用 `CeladonBodyBlend` 把原体色向青灰釉的两端颜色 (0.122, 0.175, 0.153) 和 (0.232, 0.307, 0.257) 过渡。两端由釉厚遮罩混合。压小开片和窑斑的对比，让近看有制作纹理，远看仍是一颗连续的瓷球。
2. 在 Roughness 节点加 `CeladonPolish`，把原粗糙度与一条更光滑的釉面曲线混合。后者由釉厚决定，开片处只加少量粗糙度。在 `MI_CourtyardCeladon` 取 `CeladonBodyBlend` 0.91、`CeladonPolish` 0.78、`CrazeStrength` 0.31、`CourtyardBounce` 0.19、`BrushDensity` 0.38、`GlazeWarmth` 0.10。
3. 用独立的矩形光 `Courtyard sky seen in the celadon glaze` 表示近处开口在釉上的映光。它位于 (1900, −177, 465) cm，照向 (1760, 0, 31) cm，宽高 159 × 86 cm，衰减距离 610 cm，强度 290。球体保留原通道并接收通道 1，该灯只启用通道 1，漫反射比例 0，镜面比例 1。用固定低机位比较关灯、弱光和强光，避免球上出现刺眼白点。

主机位取球体内部同一选区，球面亮度中位值从 122 降至 99，目标图约 78。新版与石面分开，同时保留可读的球底暗部。目标图的最亮反射面积更宽，新版还有一点偏集中的亮斑。更新间接反射后，用随球镜头再看球在暗处、湿石上和穿门时的辨识度。

正常跟随镜头由出生点滚过月门进入竹径，最远到 X≈46.19 m。另用固定步长慢滚 3.50 m，160 次地面接触查询全部命中，坐标、速度和宽石板版本逐项一致。录像以 20 帧每秒导出 160 张连续的 UE 游戏截图。

## 东侧竹槽的石材与落地感

[目标图与同机位前后](Evidence/RainGardenEastTroughFootCompare.jpg) · [斜侧近拍和浅水边试玩](Evidence/RainGardenEastTroughFootPlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardEastTrough.blend)

1. 固定主机位和东槽低机位，比较槽体投影开关和右墙补光强弱。关掉槽体投影能提亮靠地的一圈，但槽身仍像一块偏黑的斜面。提高照墙的灯也无法补回面向道路的石材轮廓。
2. 在 [东槽建模脚本](../SourceArt/GateStudy/courtyard_right_forecourt.py) 的 `trough()` 里收小槽口的挑出，让底部外扩并做成一圈低脚。内圈仍包住土面。重导入 `CourtyardEastTaperedTrough` 并用新网格更新实体碰撞。原位置 (2260, 350, 1) cm，偏航 −5°。用模板石材另建 `MI_EastTroughDressedStone`，使槽面能显出石纹及潮湿阴影，底色乘色取线性 RGB (0.58, 0.64, 0.63)。
3. [槽脚苔藓脚本](../SourceArt/GateStudy/courtyard_east_trough_moss.py) 从现有铺石取高度，把小簇苔藓贴在槽脚与石面的接缝。新加三处低蕨，均关闭碰撞。补光 `Damp courtyard bounce on the east trough` 放在 (1860, 172, 225) cm，朝向 (2260, 328, 19) cm，面积 245 × 185 cm，半径 675 cm，强度 120。槽体与苔藓接收该灯的通道 2。然后重烘焙平面与立方体反射。
4. 三条横向查询命中新槽体。从 Y≈1.34 m 按键滚向槽体时，球最远到 Y≈2.07 m，随后发生横向反弹。近侧浅水路线有 62 次向下查询命中，坐标与此前记录逐项一致。正常跟随镜头另从出生点滚过月门，在林径制动。现版槽脚比旧版更容易读到，远看的土带仍比参考稀疏，右墙脚缺少参考里的碎石与苔色变化。

## 跟随镜头经过浅水时的倒影

[目标图与主机位前后](Evidence/RainGardenApronFollowCompare.jpg) · [水边机位三档对照](Evidence/RainGardenApronFollowDetail.jpg) · [沿浅水滚球实录](Evidence/RainGardenApronFollowRoll.mp4)

1. 先在正常跟随镜头记录水边侧线的眼点与方向。球滚到 X≈17.53 m 时，眼点约 (1115, 180, 164) cm，俯角 12°，水平朝向 0°。把 `Target frame/04 Review` 的 `Apron reflection side review camera` 放在 (1115, 181, 164) cm，水平视野 77°。第一次把侧相机摆在石路的另一侧，它离这条实际眼点路线过远，玩家经过水边时几乎用不到捕捉图。
2. 在 [镜像捕捉脚本](../SourceArt/GateStudy/bake_apron_view.py) 运行 `bake()`，依次更新主视角和侧视角的镜像图片及投影参数。地面排除规则沿用已复测的列表。两套捕捉仍使用水面高度 0.27 cm。
3. 在 `M_ApronReflectionView` 的投影混合节点中，以画幅可用范围和距离决定两张图的贡献，远离捕捉范围则逐渐回到原立方体反射。侧相机的距离计算把横向离位的权重加到 1.50，沿路方向为 0.81，垂直为 1.22。距离从 29 cm 到 238 cm 渐退。在 `MI_ApronReflectionView` 选择 `ApronSideMix` 0.84、`ApronSideGain` 1.11，保留水深遮罩和球体倒影，在浅水亮斑采用 0.87 的亮度压缩拐点。
4. 水边固定机位的近水选区，屏幕亮度第 90 百分位从 62 升至 74。侧线 62 次地面查询全部命中，坐标与此前完全相同。其中 50 个取样的眼点进入侧捕捉的加权距离范围。用同一趟 62 帧、20 帧每秒的实录检查随球视角，另用正常镜头滚过月门并在林径制动。倒影在主机位仍比目标偏暗，玩家离开捕捉范围后由立方体反射继续提供水面的环境轮廓。\n
## 东墙石基和木柱落脚

[目标图与同机位前后](Evidence/RainGardenEastFootingCompare.jpg) · [斜侧近拍](Evidence/RainGardenEastFootingDetail.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardEastFooting.blend)

1. 锁定主机位和东墙近机位，在世界大纲核对 `Target frame/06 Right bamboo verge` 下的原墙边和柱脚。原挡边内侧位于 Y=522.5 cm。美术网格共用 (−270, 545, 0) cm 的落位点，沿墙延伸 34 m。
2. 运行 [建模脚本](../SourceArt/GateStudy/courtyard_east_footing.py) 生成石基、五个柱脚及苔藓。石基顶面高度约 48–50 cm，给每块的棱边和接缝留出差异。柱脚跟木柱的位置对齐，苔藓集中在路侧石缝附近。三组网格可在同一 Blender 文件里单独编辑。
3. 在 UE 导入三组网格。石基和柱脚使用从槽体石材派生的 `MI_EastFootingStone`，线性 RGB 乘色 (0.77, 0.80, 0.77)。苔藓沿用槽脚材质。将对应的旧挡边及柱脚移到 `Dressed wall footing/Collision`，仅关闭网格组件可见性。新网格关闭碰撞。最后依次重烘立方体与两张水面平面倒影。
4. 比较打开新旧模型时的同机位实拍，再看水边和正常跟随镜头。东侧 8 条横向射线命中和改造前一致，贴水路线 62 次向下查询均命中且位置逐项一致。正常跟随镜头滚过月门至 X≈46.18 m，在林径制动。

这次改动能看到木柱与墙脚的承接。对比局部放大，目标图里的墙脚更亮，苔痕沿低处更连续，石路也更靠近墙脚。UE 当前的宽土带仍把两者分开。收窄土带前，用侧线试玩检查会不会把薄水、竹影和瓷球挤在同一块区域。

## 东侧石铺收边与竹根土带

[目标图与同机位前后](Evidence/RainGardenEastPavingCompare.jpg) · [墙脚近拍和跟随镜头](Evidence/RainGardenEastPavingDetail.jpg)

1. 先锁定主镜头和墙脚近镜头。用这两个视角对比主路 Y=355 cm 的石边和约 Y=521 cm 的石基内沿，确认原先两者之间露出过宽的土带。
2. 运行 [东侧石铺脚本](../SourceArt/GateStudy/courtyard_east_paving.py)，复用 [主路石板生成逻辑](../SourceArt/GateStudy/courtyard_worn_paving.py)。加铺从 X=1490 cm 开始，宽度沿路由约 32 cm 渐增至 1.3–1.47 m，边缘高度与旧铺面几乎齐平。原主路网格重新生成后与改动前逐字节一致。
3. 导入两组网格，取主路演员的变换。石板沿用主路的湿石材实例，窄土带沿用东墙湿土材质。在世界大纲 `Target frame/06 Right bamboo verge/Slate shoulder` 下分别调整两者。第一版在铺石外侧露出了灰色地基。终版把土带靠石边的过渡压到约 15 cm 内，并把露出的土面抬到基底以上。两簇散竹贴到窄土带。新网格关闭碰撞，旧基础继续承托球。更新水面的立方体和两张镜像捕捉。
4. 在新石铺区域和两侧交接处做 30 次向下查询，全部命中现有地面，命中高度为 0–1.16 cm。8 条横向查询结果与东墙石基版本一致。贴水跟随镜头的 62 个采样点及命中结果也逐项一致。从出生点穿过月门进林径时，球最远滚到 X≈46.15 m，末次记录的前向速度约 0.43 cm/s。

目标图中，湿石的细反光更广，竹影分成更细的枝叶，远处林道比 UE 当前版本更透亮。对比图保留这些差异，供下一轮按近景湿石和远景光层分别调试。

## 月门后层的树干、低灌木与林雾

[目标图与同机位前后](Evidence/RainGardenDistantGladeCompare.jpg) · [穿门与林中试玩](Evidence/RainGardenDistantGladePlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardDistantGlade.blend)

1. 锁主机位并放大门洞。再设一个门后低机位，用同样的曝光观察近处竹竿、远树枝杈和地上的低灌木。在同一个游戏会话中分别比较原场景、只加植被、以及植被加光雾的组合。只加植被时，近处亮雾仍遮住后排树干。雾移得过远时，能看到轮廓，但门洞中段过暗。
2. 用 [远景植被脚本](../SourceArt/GateStudy/courtyard_distant_glade.py) 输出枝干、树冠、低灌木三组。九棵树按深度和高低错排，十簇低灌木集中在林道后层。UE 落位用同一基点 (5030, 0, −1) cm，沿用林中枝干和双面叶材质。在 `Target frame/03 Woodland beyond the gate/Distant glade` 调整，三组关闭碰撞。
3. 将 `Distant woodland air` 中心后移到 (5150, 0, 108) cm，均匀缩放 2.50。径向和高度消光分别取 0.201 与 0.170，高度偏移 0.085、衰减 2.65。自发光线性 RGB 约为 (1.188, 1.250, 1.113)。将原林中面光强度降至 760，另在 (5830, −175, 535) cm 放一盏 480 × 330 cm 的矩形灯，照向 (5250, 28, 95) cm，强度 572，衰减 1150 cm，镜面系数 0.02。两处光分别用于原林径和后排植被。重烘环境立方体和水面的两张镜像捕捉。
4. 用实际跟随镜头确认从庭院到林径的视觉过渡，再用固定机位对照目标。目标图上方有更大范围的天空缝隙，底部可读的远树与低灌木也更多。新版仍可继续疏开中段树冠，并让天空与灌木分到不同的亮度层。

固定门洞选区的屏幕亮度中位值从约 101 降到 89，AI 目标约 114。当前版以保住树干的对比为先，门洞整体亮度仍要通过天光和植被受光继续补足。

新版跟随镜头从出生点滚过月门，到达 X≈50.36 m 后反向制动，采样结束时仍以约 6.7 cm/s 向后缓移。48 次林道地面查询全部命中，结果与此前逐项一致。贴水侧线的 62 个采样也与此前一致。

## 疏开林间视线与补光

[目标图与同机位前后](Evidence/RainGardenWoodlandWindowCompare.jpg) · [穿门与林径实拍](Evidence/RainGardenWoodlandWindowPlay.jpg)

1. 以主相机和林径低机位做对照。依次测试原样、仅疏开近竹、扩宽中段树列、以及扩宽后加光。另试整体抬高枝冠。从庭院看，抬高后一部分叶片到了门洞上缘，反而盖住原有天光。
2. 在世界大纲 `Target frame/03 Woodland beyond the gate` 找到近门竹、连续竹林、中段阔叶和小树、深处远景。枝干和叶片用同一组变换。以中线 Y=0 为支点，分别将近竹、中段树列、深处植被的横向位置和横向缩放乘以 1.38、1.55、1.11。高度沿用原版。操作前记录源变换，避免反复把相同倍率叠加到已修改的演员上。
3. 保留原雾参数，将 `Diffuse skylight above the woodland clearing` 的强度从 760 调到 920，`Glade rear skylight` 从 572 调到 755。前者负责让林径过门后的侧边显出来，后者给深处树干和低灌木一点分离度。最后更新立方体与两处平面水面捕捉。
4. 终版保住了门洞上缘的亮区，林径两侧和中段树干更好辨认。目标图里的蓝灰天空面积仍更大。继续靠提高林中灯强度会先把叶子照亮。后续要从模型里单独疏开伸入窗口的枝叶，再判断天空和石路反光。

门洞同一选区的屏幕亮度中位值由 89 到 98，目标约 114。正常跟随镜头最远滚到 X≈50.36 m，随后反向制动。林径 48 次向下查询和浅水路线 62 次采样的结果均与上一版逐项一致。

## 月门里的天空开口

[目标与同机位实拍](Evidence/RainGardenSkyGapCompare.jpg) · [穿门和林径试玩](Evidence/RainGardenSkyGapPlay.jpg) · [Blender 网格原件](../SourceArt/GateStudy/DCC/CourtyardSkyGap.blend)

1. 用主机位与林径机位做遮挡检查。依次临时隐藏近竹叶、中段阔叶、后排叶冠，再恢复。中段和后排叶冠一起挡住了门洞上方的天光。整组隐藏时，两侧枝条显得过秃。
2. 运行 [局部修剪脚本](../SourceArt/GateStudy/courtyard_sky_pruning.py)。用各演员的实际位置和缩放，将每片叶子的中心投影到 1920 × 1080 主机位。修剪区集中在约第 182–327 行，横向宽度和中心随高度变化，边缘用固定随机种子渐退。每次删整片叶子，保住留下叶片的 UV、顶点颜色和五顶点形状。原始网格仍可用。
3. 第一轮近看时，后排中央的竹竿在开口里成束叠在一起。将最后九根竹子按根部索引分别向两侧移，杆与叶共享位移。将输出的五个 GLB 分配给原演员，保留它们的材质、变换和碰撞设置。重新烘焙立方体和两张平面倒影。
4. 比较整帧和门洞放大图，再从正常跟随镜头驶入林径。UE 的天空开口已经可见，色调仍偏暖。目标图中天空更冷，近树的树干更粗，林道远端更像自然林缘。

实测球从出生点滚过月门，最远到 X≈50.36 m。林道 48 次接触查询、东侧 8 次横向查询及贴水 62 次采样均与上一版逐项一致。

## 门洞天空的云层与冷色远雾

[目标与同机位实拍](Evidence/RainGardenGateCloudsCompare.jpg) · [穿门和林径实拍](Evidence/RainGardenGateCloudsPlay.jpg)

1. 固定主机位和穿门后的林径机位。用动态材质实例和局部雾参数分别比较原场景、只改天空与两者同改。第一版直接把天空颜色混入背景，门洞中的亮度明显降低。第二版把云层明暗变化乘到原有天空上，保留调整前的天空作亮度基线。
2. 在 `M_CourtyardOvercastSky` 自发光 Custom 节点，把原输出存为 `prior`，接上[云层片段](../SourceArt/GateStudy/woodland_sky_clouds.hlsl)。它按世界视线方向叠加三层波形，并用平滑遮罩限在树林方向的低仰角。屋檐上方拍摄时另有更高角度的原天空。将 `MI_WoodlandSkyClouds` 的 WoodlandCloudMix 与 WoodlandSkyCool 都设为 0.98，应用到天空演员。
3. 在 `Distant woodland air` 把自发光线性 RGB 调为约 (1.016, 1.183, 1.373)。径向和高度消光分别取 0.197、0.167。低机位检查球、路边植被和远树之间的明暗，旧版偏黄白的远雾过渡为较冷的灰色。随后重新烘焙立方体和两张平面水面倒影。
4. 门洞上缘的天空与左右叶片之间有了更清楚的色差。参考帧的天空还更亮，云层的亮暗尺度也更大。当前林中对着雾看会偏蓝，离参考的自然林缘还差一层近树和地表细节。

主机位同一块天空选区的屏幕 RGB 中位值由 (206, 204, 192) 变为 (200, 204, 201)，目标图为 (213, 218, 223)。正常跟随镜头越门后最远到 X≈50.35 m。林道 48 次地面查询、东墙 8 次横向查询和贴水侧线 62 次采样均与上一版逐项一致。

## 球前湿石的细反光

[目标与同机位实拍](Evidence/RainGardenSlateScatteredCompare.jpg) · [斜侧和慢滚帧](Evidence/RainGardenSlateScatteredPlay.jpg) · [连续慢滚实录](Evidence/RainGardenSlateScatteredSlowRoll.mp4)

1. 固定主机位和右侧斜机位，分别观察球底、石缝和积水边界。原湿石的亮带较窄，反光沿中线聚集。第一轮用大尺度湿度遮罩打散后出现成块白斑，侧看像独立的水渍。
2. 在 `M_WornSlateRain` 自发光的薄膜计算中，在 `rainStrip` 后接[细反光片段](../SourceArt/GateStudy/slate_scattered_film.hlsl)。保留当前反射方向、湿度和球底接触暗部。减小大尺度湿度遮罩的权重，改用细粒度噪声和定向的矿物纹理调制亮度。以像素覆盖范围平滑细纹，避免远处出现高频闪烁。右侧积水使用独立表面，在对比时保持同一套水面设置。
3. 在 `MI_WornSlateRain` 取 SlateFilmBreakup 0.82、SlateRunoffStrength 4.40、SlateRunoffWidth 61 cm。这个宽度控制亮带的分布，积水的边界来自另一份网格。更新立方体和两张平面捕捉后，用同机位对照亮部、石缝和斜看时的衰减，再用正常跟随镜头慢滚。
4. 调整后，石板中段的细碎反光分布更宽，连成一条白带的趋势减弱。AI 目标图的少量强反光仍更亮，尤其是靠真实积水边缘的一圈。

球前固定选区的 8 位屏幕亮度中位值由 81 升到 94，目标是 92。第 98 百分位由 149 到 146，目标约 187。新版补了石面的中间亮度，最强的小面积反光仍偏弱。

慢滚实测约 3.50 m，160 次接触查询全部命中，运动数据与前版慢滚逐项一致。实录为实际游戏画面的 160 张连续截图，20 帧每秒，共 8 秒。跟随镜头复测到林径约 50.36 m，林径 48 次地面查询和贴水路线 62 次采样也与前版一致。

## 右侧浅水的竹影与水边细光

[目标与同机位实拍](Evidence/RainGardenApronFilamentCompare.jpg) · [贴水固定机位与跟随镜头](Evidence/RainGardenApronFilamentPlay.jpg) · [贴水滚动实录](Evidence/RainGardenApronFilamentRoll.mp4)

1. 固定主机位、贴水机位和靠月门端的水边机位。对比原材质、单独加强竹影、加入浅边高光三种组合。旧版水面补亮会把倒影里的暗竹竿和天空一起抬亮，远看像一块模糊的亮面。
2. 在 `M_ApronReflectionView` 的投影混合 Custom 节点，把[浅边反光片段](../SourceArt/GateStudy/apron_water_filaments.hlsl)插在计算 skylight 后、最终输出前。在 FilmDepth 接水面网格的 Vertex Color Alpha。通过当前清晰镜像和模糊镜像的亮度比例区分暗竹影和亮背景。浅边亮光只在较浅的水面深度区间与有效镜像区域出现。球体反射仍沿用原网格和混合方式。
3. 在 `MI_ApronReflectionView` 取 ApronFilamentShade 0.68、ApronFilmEdgeLight 1.72、ApronPlanarMip 0.16、ApronCaptureDetail 0.94、PlanarReflectionGain 17.1、ApronSkyOpeningGain 29。两张镜像源图沿用原版本。主机位的水面暗部略深；贴水机位较亮像素的第 90 百分位从约 87 升到 98。放大仍能看出矩形墙檐映光和目标中细长天光之间的差别。

贴水镜头连续采了 62 帧，向下查询全部命中，运动记录与上一版逐项一致。录像以 20 帧每秒编码并解码核对，共约 3.1 秒。正常跟随镜头穿过月门，在 X≈50.37 m 处制动，林道 48 次地面查询与上一版一致。

## 石板低处的窄水迹

[目标与同机位实拍](Evidence/RainGardenStoneRunnelCompare.jpg) · [贴水固定机位与跟随镜头](Evidence/RainGardenStoneRunnelPlay.jpg) · [贴水滚动实录](Evidence/RainGardenStoneRunnelRoll.mp4) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardStoneRunnel.blend)

1. 固定主机位、贴水机位和靠门的一处低机位。测原水网格与两档候选。模型面积由约 7.73 平方米收为约 3.56 或 2.64 平方米，这里的面积是几何统计，实际可见面积还受材质透明度影响。选择 3.56 平方米档，保留贴水时足够的竹影和一部分球体倒影。
2. 运行[窄水迹脚本](../SourceArt/GateStudy/courtyard_stone_runnel.py)。沿石板低处设定 23 个断面站点，逐段调整水迹中心和半宽，在三个低窄处加入断点。沿用原石板高度、积水高程与水深 Alpha，然后在新水边加渐隐。石板略高于水面的位置由原高度规则排除。用 Blender 可单独查看石板和输出水网格。
3. 把生成的 GLB 导入 UE，替换 `Still rain on right side of gate apron` 的网格，保留演员原位置、`MI_ApronReflectionView` 和无碰撞设置。用实际跟随镜头观察水边的倒影是否突然跳变。固定机位下，原本连成宽片的倒影被拆开，右侧露出更多湿石。最靠镜头的檐口在轮廓内仍有一段明显的斜线。

实测贴水路线 62 次接触查询全部命中，数据与上一版逐项一致。林道 48 次向下查询和东墙八次横向查询也与上一版一致。正常跟随镜头最远到 X≈50.41 m。主机位水边个别露出的深色石面仍需补湿干过渡。

## 窄水迹与石板之间的湿边

[目标与同机位实拍](Evidence/RainGardenRunnelMarginCompare.jpg) · [水边固定机位与跟随镜头](Evidence/RainGardenRunnelMarginPlay.jpg) · [贴水滚动实录](Evidence/RainGardenRunnelMarginRoll.mp4)

1. 运行[湿边遮罩生成脚本](../SourceArt/GateStudy/courtyard_runnel_damp_mask.py)。输入已落进场景的 `CourtyardStoneRunnel.glb`。将水深 Alpha 重新栅格化，测量每个像素到水面的距离。红通道为向外约 33 cm 的露石湿边，绿通道为靠水窄边，蓝通道存原水深。按原水深压低浸在水下的湿边影响。
2. 将[源遮罩](../SourceArt/GateStudy/CourtyardRunnelDampMask.png)作为线性遮罩导入。用[采样片段](../SourceArt/GateStudy/slate_runnel_margin.hlsl)在固定的世界平面读取。石材颜色、粗糙度和薄膜反光分别使用该遮罩的两个湿边通道。黄亮石与灰暗石仍沿用各自原贴图和法线。保留积水本身的透明度。
3. 固定主机位、贴水和水边三个观察点，比较 SlateRunnelDampMargin 为 0、0.48 和 0.85。选用 0.85。在贴水固定机位，包含石面和水缘的选区第 90 百分位由约 87 升至 100。主机位差异小，新增湿边更适合靠近观察。最近的一段水里仍有较宽的斜向檐影。

贴水路线 62 次地面查询与上一版逐项一致。62 帧按 20 帧每秒编码并解码核对，共约 3.1 秒。正常跟随镜头走到林径约 50.38 m，林道 48 次地面查询与东墙 8 次横向查询也与上一版一致。

## 控制最近一段水面的檐影

[目标与同机位实拍](Evidence/RainGardenRunnelBeamCompare.jpg) · [贴水跟随与斜侧机位](Evidence/RainGardenRunnelBeamPlay.jpg) · [贴水滚动实录](Evidence/RainGardenRunnelBeamRoll.mp4)

1. 在游戏中固定主相机，分别比较完整水材质、仅立方体、仅平面镜像、仅补亮及隐藏水面。宽斜影在立方体单独输出时仍出现，隐藏水面后消失。用主机位的反射方向反查，斜线几处采样的射线在靠东墙时高度约 378–389 cm，与现有檐梁内侧相符。
2. 初试在材质输出端按世界位置压低亮度，收益较小。改用[浅水专用立方体捕捉](../SourceArt/GateStudy/bake_apron_eave_cube.py)。它读取水材质现有探针位置，保持盒投影范围，在立方体捕捉中排除一根东侧檐梁。保存 `T_ApronQuietEaveReflection` 并绑定到 `MI_ApronReflectionView` 的 CourtyardCube。直接可见的木构与两张平面镜像都仍保留。
3. 主机位固定斜线上一处小选区的平均亮度从约 52 降到 35。斜线仍有残留，右侧原本很暗的水面略亮。近处仍能看到竹影。观察时留意最近的水面是否变成一片灰色，这里和目标的细亮水面仍有差距。

贴水路线 62 次地面查询逐项与前版一致，录像为 62 帧、20 帧每秒，约 3.1 秒。正常跟随镜头最远到林径约 50.35 m，林道 48 次地面查询与东墙 8 次横向查询也与前版一致。

## 西侧花槽旁的断石与支撑块

[目标与同机位实拍](Evidence/RainGardenFracturedWestSlateCompare.jpg) · [低机位前后和贴左滚动](Evidence/RainGardenFracturedWestSlatePlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardFracturedSlate.blend)

1. 固定主机位和左侧低机位。目标图里大断石有斜向断面，小石块露在大石下侧。原 UE 网格的边缘更规则，断面读成了几层平直的石板。
2. 运行[断石生成脚本](../SourceArt/GateStudy/courtyard_fractured_slate.py)，沿用原断石轮廓和约 (1660, −240, 0) cm 的落位点。在轮廓上加不规则缺口，用相连的环生成石面，顶面和侧面的法线分开，底部封合。将最大的支撑片稍向露出的一侧移。侧看时确认碎片外表面朝外，从底部观察也能看到完整断面。
3. 在 UE 将两组新网格使用独立实例 `MI_FracturedSlate`，复用旧石材的扫描贴图并加强断石法线。原断石与碎块的碰撞保留，新组仅负责显示。用低机位切换新旧模型作对照，最后更新庭院立方体、水面的两个镜像和浅水专用立方体。
4. 新版的石边有细小凹凸，断石和支撑片的关系更好读。目标图的断面粗糙度变化更强，花槽上缘的接缝也更窄，仍是左前景最明显的两处差距。

终版贴左路线实测 78 次向下查询全部命中，轨迹与此前一致。左侧 6 条横向查询仍命中原花槽与断石碰撞，右侧 62 个记录点也与上一版逐项一致。本轮中线跟随镜头到达林径约 50.36 m。

## 西侧花槽的压顶接合

[目标与同机位实拍](Evidence/RainGardenWestSeatedTroughCompare.jpg) · [近拍对照与贴左试玩](Evidence/RainGardenWestSeatedTroughPlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardLaidWestTrough.blend)

1. 锁定左侧低机位。临路的压顶下原有粗黑带，主要是压顶挑口投到槽身而形成的阴影。第一轮只把槽身补到压顶下，黑带仍在，说明还需要缩短挑口。
2. 运行[花槽建模脚本](../SourceArt/GateStudy/courtyard_laid_trough.py)。用连续的断面搭起槽身临路侧，在压顶下只留一条浅接缝。把外挑减至几毫米。槽内土面、竹根位置、压顶上缘的总体高度沿用现有布置。
3. 导入 `CourtyardLaidWestTrough`，放在原花槽的变换位置，使用原石材实例。将原花槽留在 `Trough Collision` 文件夹并关掉网格可见性。新网格关闭碰撞。重新烘焙庭院立方体、浅水专用立方体和两张平面镜像。
4. 用同一低机位切换新旧模型，查看压顶、槽身、槽脚苔色和新断石远近是否接得上。参考图的槽身有更多细小破损和潮痕，新版的侧面仍显得更规整。

固定低机位沿槽身取样，黑带的纵向厚度中位值从约 29.5 像素降至 4 像素。贴左的 78 个接触采样、右侧的 62 个采样和左侧 6 条横向碰撞查询与上一版一致。正常跟随镜头穿门后最远到 X≈50.37 m。

## 西侧花槽的孔蚀、潮痕与缺口

[目标与同机位实拍](Evidence/RainGardenWestWeatheredTroughCompare.jpg) · [近拍与贴左试玩](Evidence/RainGardenWestWeatheredTroughPlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardLaidWestTrough.blend)

1. 固定主机位和两处左侧近机位，先比较纯材质。用原石材复制出独立的西槽父材质和实例。把[风化遮罩](../SourceArt/GateStudy/trough_stone_weather.hlsl)接到世界位置与顶点法线，三个输出分别控制孔蚀、浅色矿斑、槽脚潮痕。颜色、粗糙度和扫描法线的强度分别使用这些遮罩。材质按屏幕像素覆盖范围衰减最细的孔蚀，远看时保留中等尺度的纹理。
2. 试玩比较 TroughWeatherStrength 为 0、0.51、0.87。选用 0.87。把潮痕更多留在下沿，压顶保持较干的石面。确认转动相机时材质斑纹贴在同一个位置。
3. 用[花槽建模脚本](../SourceArt/GateStudy/courtyard_laid_trough.py)在压顶临路侧留六处小缺口，深度约 8–12 mm。重导入后，原压顶、槽身接缝位置和玩法碰撞仍可用。更新庭院、浅水专用立方体和两张平面反射。
4. 在参考图里，较亮的石料断面和成团的槽脚苔藓同时形成自然过渡。新版的浅色斑点和压顶缺口在近拍已可辨，槽脚苔藓仍偏稀，远处墙脚与左槽还需继续统一。

贴左路线 78 个地面采样、贴水路线 62 个采样、左侧 6 条横向碰撞查询均与前版一致。正常跟随镜头穿门进入林径，最远到 X≈50.37 m。

## 西侧槽脚与墙脚的苔藓

[目标与同机位实拍](Evidence/RainGardenWestMossCompare.jpg) · [槽脚前后与贴左试玩](Evidence/RainGardenWestMossPlay.jpg) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardWestMossColonies.blend)

1. 用[生成脚本](../SourceArt/GateStudy/courtyard_west_moss.py)读取西侧石板和墙脚土带的表面高度。先沿槽身与石板的接缝布置疏密不同的簇，再沿墙脚土带续接。簇内用约 2–10 mm 高的不规则冠部和少量细叶，颜色从几组相邻的灰绿里取值。
2. 导入网格并沿用旧苔藓的场景变换。复制原有苔藓材质，开启双面让细叶从转向后的玩家镜头也能看到。关闭旧网格显示，关闭新网格碰撞。更新庭院和浅水的立方体与平面反射。
3. 固定左侧低机位切换两套苔藓，再经过同一区域。近拍能看见原先显眼的薄片边被更细的簇状边缘取代。目标图里石脚还混有更多成丛的叶片与较亮的断石，仍需要对照。

正常跟随镜头穿过月门进入林径，最远到 X≈50.36 m。贴左 78 个、贴水 62 个采样与上版一致。地面支撑取样及两侧横向碰撞查询也一致。

主机位里，目标图的前景断石和花槽主要收在画面左缘，当前画面里它们更靠近铺地中线。目标图右侧反光能读出断续的水迹和树影，当前右侧暗部更大，前景侧槽仍像一整条边界。用同机位先核对这两处的大形，再评估草叶与石面细节。

## 西侧花槽与断石的摆位

[目标与同机位前后对比](Evidence/RainGardenWestLayoutCompare.jpg) · [跟随镜头与左侧近拍](Evidence/RainGardenWestLayoutPlay.jpg)

1. 锁定目标审片相机。用临时试玩分别试移花槽的横向位置和纵深。单独向墙侧移动会腾出路径，但断石在画面中仍明显偏低。
2. 将槽体、槽内土面、同槽竹与蕨、端部断石和对应碰撞朝月门平移 95 cm，向西墙平移 26 cm。用正常跟随镜头检查槽前端和墙之间的缝。用同样的偏移重采样槽脚苔藓的石面高度，保留远处墙脚簇的落位。重新烘焙反射。
3. 用原机位截取同一球位，然后录取贴左和贴水采样。六条固定左向探测的首次碰撞距离增加约 20–77 cm。贴左 78 个、贴水 62 个接触采样和穿门后的 48 个支撑查询均与上一版一致。正常随球镜头穿过月门，最远到 X≈50.38 m。

主机位可见的石路向左延伸，断石底部也比原来更靠近目标图的位置。花槽近端仍偏直、压顶线仍在画面里向前延伸，右侧浅水暗边仍比参考连续。

## 右侧浅水的分段与露石

[目标与同机位前后对比](Evidence/RainGardenStonePocketsCompare.jpg) · [关闭水面检查](Evidence/RainGardenStonePocketsSide.jpg) · [贴水滚动实录](Evidence/RainGardenStonePocketsRoll.mp4) · [Blender 石板与水面](../SourceArt/GateStudy/DCC/CourtyardStonePockets.blend)

1. 用主机位和贴水机位比较原网格、临时隐藏水面、新网格和加重平面反射四种状态。关掉水面后，连续的亮边消失，仍能看见深色石板。断口要在水面可见范围上做，石面的深浅也要单独检查。
2. 运行[水面生成脚本](../SourceArt/GateStudy/courtyard_stone_runnel.py)的 --pockets 选项。沿既有排水低处设四道略带斜度的断口，中心切线保留约 19–30 cm 的间隔，用短过渡软化两端。水面仍按实际石板高度裁出，网格面积从 3.56 m² 收到 3.26 m²。
3. 运行[湿边遮罩脚本](../SourceArt/GateStudy/courtyard_runnel_damp_mask.py)的 --pockets 选项。将新遮罩绑定到石面材质的原遮罩输入，在 UE 替换水网格，保留无碰撞及原反射强度。重新烘焙反射。主机位最靠近镜头的两段水之间能看到露出的石板，贴水看仍保留水边细反光。
4. 用玩家跟随镜头贴水录制。62 次接触采样和穿门后的 48 次支撑查询各自与前版一致，正常跟随镜头最远到 X≈50.38 m。实录从实际游戏截取 62 帧，以 20 帧每秒编码并解码核对，共 3.1 秒。

主机位近水仍有清晰的斜向檐影，远处水迹也以亮块为主。目标图的倒影能读出更亮、更细的树干与天光间隙，右侧石面仍需收窄暗部。

## 东侧石路的天光回照

[目标与同机位前后对比](Evidence/RainGardenEastSkyCompare.jpg) · [东槽近景与跟随镜头](Evidence/RainGardenEastSkyPlay.jpg) · [贴水滚动实录](Evidence/RainGardenEastSkyRoll.mp4)

1. 固定主机位和东槽近机位。试着提高现有东墙面光，再试把它朝石路调向。前者未能打开前景，后者让远处东墙变暗。保留原东墙面光，在铺地上方另设一个模拟宽面天光回照的矩形灯。
2. 在矩形灯 Soft return from the open sky on the east paving 设置坐标 (1595, 244, 315) cm，朝向 (1960, 316, 12) cm，光源尺寸 480 × 290 cm，衰减半径 740 cm，强度 650，线性颜色 (0.92, 0.96, 1.00)。镜面系数取 0.08，关闭此灯的投影。主光仍负责球底和石缝的阴影。随后重新烘焙水面和平面、立方体反射。
3. 将三张图统一缩放到 1920 × 1080。对右侧两块石面的相同屏幕选区测 8 位亮度中位值，分别由约 20、15 提到 58、54，目标图约为 62、57。球前的中位值由 115 收到 96，目标约为 91。这些数字衡量当前画面的明暗关系，目标图与工程里的石板并非同一表面。
4. 用贴水跟随镜头检查球底、石纹和浅水边缘，实际截取 62 帧并解码核对，实录为 3.1 秒。贴水 62 次采样与前版一致。从门前单独启动的滚动测试，球从 X≈23.70 m 通过月门到 X≈34.00 m，114 次地面接触查询均命中。另试了提高水面的天空和平面反射增益，倒影细节改善有限，本轮沿用原增益。

新版右侧石板可读，球前不再像一条发白的带。最近的水面有偏蓝的薄膜感，远水的树影和天光间隙仍比目标模糊。带逐帧截图的测试出现过两次 D3D12 设备挂起，开启和关闭新增灯投影的版本各一次。最终版本完成了贴水录制和一次独立的过门测试。从出生点连续到林径的稳定性仍待复测。

## 加宽浅水的反射捕捉

[目标与同机位前后对比](Evidence/RainGardenApronOverscanCompare.jpg) · [贴水跟随镜头](Evidence/RainGardenApronOverscanRoll.mp4)

1. 固定主机位和贴水机位试拍。调高水面覆盖率让部分石缝变淡，压低较深处的蓝灰底色和抬高捕捉细纹也未恢复目标图里的树影。试拍结束后恢复正式水面材质。
2. 在[反射捕捉脚本](../SourceArt/GateStudy/bake_apron_view.py)里把主、侧两处镜像捕捉的水平视场各加 18°，上限 110°。主捕捉由 77° 变为 95°。仍以同一水面高程翻转捕捉眼位，并用实际捕捉的视场角更新材质投影参数。玩家与审片相机的视场保持原值。
3. 以水深 Alpha 大于 0.35 的 5,654 个源顶点投影到主镜像。避开纹理边缘 4% 渐隐范围的顶点由 5,552 个增至 5,654 个，其中 10 个旧版落在捕捉范围以外。该统计只表示捕捉覆盖，画面里的树影还取决于反射方向上实际能看到的内容。
4. 跟随镜头贴水滚动的 62 次地面接触查询与前版逐项一致。实录来自这次实际游戏截图，以 20 帧每秒编码并解码核对，共 3.1 秒。

新版增加了外缘捕捉余量，主机位水面观感变化较小。当前镜像中主要可见檐梁和墙面，目标里的细树影与天光纵深仍待从反射内容本身解决。

## 东侧浅水反射的竹枝与天空亮面

[目标和同机位前后对比](Evidence/RainGardenEastBambooCompare.jpg) · [贴水近拍与镜像源图](Evidence/RainGardenEastBambooCapture.jpg) · [贴水滚动实录](Evidence/RainGardenEastBambooRoll.mp4)

1. 从镜像审片相机向前景水面取射线。用现有网格位置核对，近水的一条射线在东檐内边抵达约 (2139, 519, 427) cm，落在檐梁的上缘附近。另两条射线在墙前约 3 m 高处掠过，能映到竹叶。分别试拍旧捕捉、仅排除东檐梁、加入竹子和背景后的版本。
2. 沿东墙内外放置三小簇实体竹，复用 Courtyard bamboo 11 的网格及材质，坐标分别为 (2100, 498, 1)、(2443, 602, 1) 和 (2830, 595, 2) cm。三个簇采用不同的旋转和竖向缩放，关闭碰撞和投影。烘焙时从两张浅水平面镜像里排除东檐梁，游戏场景里仍使用原檐梁。
3. 在[平面镜像脚本](../SourceArt/GateStudy/bake_apron_view.py)中，在竹枝后临时生成一块带羽化边的自发光背景。用 M_ApronDiffuseSkySlot，中心 (2880, 715, 572) cm，宽高 2100 × 440 cm。材质使用线性 RGB (3.50, 3.65, 3.80)，横向和竖向透明度各由 UV 边缘渐隐。两张平面镜像烘焙后各自销毁临时面片，玩家镜头里看到的是正常庭院。保持现有镜像与立方体的混合比例。
4. 同机位对照，前景浅水里原先最明显的一段斜梁倒影变淡，捕捉源图中右侧浅色背景能衬出细竹枝。浅水里的效果比源图弱，中远水面尚缺目标图里断续的亮反射。实际贴水滚动的 62 次地面接触与前版一致，实录来自连续 62 帧实拍，以 20 帧每秒编码并解码核对。

## 月门槛的斜光与疏竹枝

[目标和同机位前后对比](Evidence/RainGardenGateSpraysCompare.jpg) · [门槛近拍与跟随镜头](Evidence/RainGardenGateSpraysPlay.jpg) · [门前慢滚实录](Evidence/RainGardenGateSpraysSlowRoll.mp4) · [Blender 竹枝原件](../SourceArt/GateStudy/DCC/CourtyardGateLightSprays.blend)

1. 固定主机位和门槛机位，比较原门后灯、较低的光源和东西两侧的第二光源。选两处落点分开的矩形光。主灯位置 (3150, −35, 258) cm，照向 (2000, 77, 0) cm，尺寸 43 × 32 cm，强度 1070。第二盏在 (3165, 144, 286) cm，照向 (2220, 78, 0) cm，尺寸 68 × 40 cm，强度 1420。两灯使用原投影设置。重新烘焙立方体和平面反射。
2. 运行[竹枝生成脚本](../SourceArt/GateStudy/courtyard_gate_light_sprays.py)。从现有两根门边斜竹的杆面伸出两枝，枝头分成少量窄叶，中间留出光隙。枝、叶分网格导入，沿用现有竹竿的原点与材质。启用投影和叶片双面投影，关闭碰撞。按同一机位比较投影开关，再靠近看枝条与竹竿的接合。
3. 主机位球前到门槛的固定石面选区，亮度中位值从 130 收到 113，目标图约 98。靠门槛看，亮区跨过多块石板，中远处树影还没有目标里的横向长影，球前也缺少几个更集中的掠射高光。
4. 在门前以跟随镜头录 1.43 m 慢滚，60 次地面接触均命中，3 秒实录由本次运行画面导出并解码核对。独立穿门测试从 X≈23.70 m 到 X≈34.00 m，114 条地面采样与上一份相同起点的过门记录逐项一致。

## 月门后的阔叶林缘和后排雾光

[目标及同机位前后对比](Evidence/RainGardenWindowBroadleafCompare.jpg) · [林径近景与跟随镜头](Evidence/RainGardenWindowBroadleafPlay.jpg) · [林中滚动实录](Evidence/RainGardenWindowBroadleafRoll.mp4) · [Blender 林缘原件](../SourceArt/GateStudy/DCC/CourtyardWindowBroadleaf.blend)

1. 用固定主机位和门后林径机位，分别临时关掉局部雾、远处背景、灌木和地形来定位灰层。隐藏局部雾时后排树干的对比增加，门洞中段也更暗，因此保留局部雾并调整它的纵深和密度。
2. 运行[林缘树脚本](../SourceArt/GateStudy/courtyard_woodland_window_trees.py)。七株阔叶树根落在两侧，基于地形采样调整根部高度。枝干和树冠共享 X=3050 cm 的原点。把完整叶片投影到审片机位，稀疏裁掉压住天空开口的叶组，保留侧边冠层。两份网格分别沿用现有枝干和叶片材质，无碰撞。
3. 将近门四簇竹子横向分别向外乘 1.28、1.28、1.14、1.14，连续竹林的杆和叶横向扩大 12%。将 Distant woodland air 放到 (5250, 0, 122) cm，均匀缩放 2.44，径向消光 0.194、高度消光 0.151、衰减 2.90，自发光线性 RGB (1.25, 1.36, 1.46)。将 Glade rear skylight 放到 (5790, −54, 412) cm，照向 (4980, 29, 18) cm，尺寸 620 × 350 cm，强度 1120。重烘焙立方体和平面反射。
4. 最终版固定主机位能看到两侧较完整的阔叶树干，后排亮斑从林径机位也能读到。门洞中下部固定选区的亮度中位值由 95 降至 84，目标约 109，此处仍偏暗。近处竹叶的大片水平形状也比目标更明显。
5. 从门前正常跟随镜头滚到林中，X≈23.70–48.98 m 的 275 次地面接触查询均命中。林中实录包含 57 个实际运行帧，以 20 帧每秒编码并复核，共 2.85 秒。

## 林径近处的曲面叶与透光

[仰拍的原叶、曲面与材质对比](Evidence/RainGardenCurvedCanopiesCompare.jpg) · [目标与整帧对照](Evidence/RainGardenCurvedCanopiesFrame.jpg) · [林中滚动实录](Evidence/RainGardenCurvedCanopiesRoll.mp4) · [Blender 曲面叶原件](../SourceArt/GateStudy/DCC/CourtyardCurvedCanopies.blend)

1. 固定林径机位逐组关闭叶片显示。镜头上方最显眼的平面叶来自 Moon gate grove sapling leaves。右侧还有 Broadleaf woodland crowns 的近叶，两组都使用原有两面透光材质。
2. 运行[曲面叶脚本](../SourceArt/GateStudy/courtyard_curved_canopies.py)。从原 GLB 逐片读取叶柄端、叶尖和原横向轴，保留叶柄端和远处叶片。两组分别重建近处 2,998 和 5,482 片。沿叶长增加五道截面，收窄叶缘，让叶脉微隆并加入少量不对称弯曲。重导入后只替换这两组无碰撞的叶片网格，保留原枝干和演员变换。
3. 复制原材质，给两组叶片绑定 M_CurvedWoodlandLeaf。把[叶脉片段](../SourceArt/GateStudy/woodland_leaf_veins.hlsl)接到 Base Color 原输出后，以 UV 描出较淡的主脉和侧脉，随像素覆盖范围衰减。Subsurface Color 的原输出按线性 RGB (0.76, 0.66, 0.72) 降低透射亮度。重烘两套反射。
4. 仰拍里，原先的直边大叶出现更圆滑的外沿和明暗过渡，顺路看时天空缝隙没有封住。两组源网格三角形从约 5.5 万增至 19.0 万。这次复测的是运行和地面接触，帧耗还没有做独立基准。林中跟随镜头 57 次地面接触与上一版逐项一致，2.85 秒实录由 57 个运行帧编码并解码核对。

## 球前湿石的分块高光

[目标及同机位前后对比](Evidence/RainGardenSlatePatchGlintsCompare.jpg) · [斜侧和跟随镜头](Evidence/RainGardenSlatePatchGlintsPlay.jpg) · [门前慢滚实录](Evidence/RainGardenSlatePatchGlintsRoll.mp4)

1. 固定主机位和斜侧机位，分别试原材质、关闭原亮带、亮带减半与拉宽。关掉原亮带时，球前出现一片偏干的深灰石面，说明原材质的局部反光仍有作用。
2. 在 M_WornSlateRain 的自发光 Custom 节点，找到计算 rainStrip 的分支，在原弱化反光之后、乘球底接触暗部之前接入[分块高光片段](../SourceArt/GateStudy/slate_patch_glints.hlsl)。以石板顶点色红通道做板间差异，蓝通道做石缝衰减。将现有世界位置湿度遮罩和反射向量结合，压低大范围的白色基底，把最亮响应留给较小的湿区。
3. 在 MI_WornSlateRain 将 SlatePatchGlints、SlatePatchAccent、SlateRunoffStrength、SlateRunoffWidth 分别设为 0.96、8.3、5.2、59 cm。重新烘焙反射。在 1920 × 1080 主机位，取 x=845–1199、y=760–1069 的球前石面，亮度中位值从 109 到 90，目标约 88。第 98 百分位从 152 到 180，目标约 184。第 90 百分位由 135 降至 116，目标约 138，说明新版仍缺一些不刺眼的中亮过渡。窄高光在斜看时衰减，右侧浅水和细树影仍有独立差距。
4. 慢滚从 X≈14.50 到 15.93 m，60 次地面接触均命中。3 秒影像以 20 帧每秒编码并解码确认。另在正常跟随镜头下从出生点连续滚过月门进林中，从 X≈9.23 到 48.96 m 的 432 次地面接触均命中，该次独立运行正常退出。

## 瓷球的青灰底色和可读开片

[目标和同机位对比](Evidence/RainGardenCeladonFiringCompare.jpg) · [釉面近拍及林径暗处](Evidence/RainGardenCeladonFiringDetail.jpg) · [玩家镜头慢滚](Evidence/RainGardenCeladonFiringRoll.mp4)

1. 在主机位和球面近机位固定球的转角。分别调青灰底色、开片强度和釉面镜面光源。开片强度过高时近看像深刻线，降低高光强度又容易把球压成一整团暗影。保留原球体 UV 和三通道釉面遮罩。
2. 在 M_CourtyardCeladon 的 Base Color Custom 节点，用[青灰釉片段](../SourceArt/GateStudy/celadon_kiln_body.hlsl)接续原底色，收窄饱和度并适度压低蓝通道。用原遮罩 B 通道区分主开片和细片，不改模型和材质 UV。M_CourtyardCeladon 的粗糙度分支仍通过 CeladonPolish 控制。MI_CourtyardCeladon 的 CeladonKilnMatte、CeladonFiredValue、CrazeStrength、CeladonPolish 分别取 0.88、0.54、0.59、0.69。
3. 把原球面矩形光源改为 226 × 137 cm、强度 195，使用原位置和原照明通道。重烘平面和立方体反射后，比较固定主机位的球面选区和林径阴影。8 位亮度中位值从 144 降至 104，目标约 78。第 98 百分位从 207 降至 147，目标约 139。球侧开片更清楚，目标的主要高光更靠球顶，新版仍略偏左前。
4. 实际跟随镜头慢滚约 1.43 m，60 条接触记录与前版逐项相同。全路线从出生点 X≈9.23 m 滚过月门到林中 X≈48.96 m，432 个接触采样与前版一致。3 秒实录由本次游戏的 60 个连续画面编码并解码核对。

## 月门灰泥立面的明暗平衡

[AI 目标与同机位前后对比](Evidence/RainGardenGateWallBalanceCompare.jpg) · [接近月门时的近景对比](Evidence/RainGardenGateWallBalanceApproach.jpg) · [玩家镜头慢滚](Evidence/RainGardenGateWallBalanceRoll.mp4)

1. 固定审片相机和门前近机位。先比较原位置增亮、正面高位和宽面回光。正面增亮使右半墙和檐梁偏亮。随后比较三组偏西灯位，离西墙最近的一组在墙角出现明显过亮区域。最终让灯退回庭院中线附近，把亮区中心留在月门左侧。
2. 在 L_RainGardenTarget 选中 Plaster bounce。将位置设为 (2050, −92, 315) cm，朝向 (2770, −190, 214) cm。矩形光宽高取 485 × 178 cm，衰减半径 970 cm，强度 900。使用原颜色、投影和镜面系数。更新庭院立方体反射、浅水立方体反射和主、侧两张浅水平面镜像。
3. 在同一 1920 × 1080 机位取固定选区，比较 8 位亮度中位值。左灰泥 (x450–689, y300–431) 由 41 到 94，目标为 93。右灰泥由 80 到 87，目标为 92。门圈左缘由 53 到 123，目标为 110，仍稍亮。球前主要湿石选区由 86 到 80，目标为 95。右侧浅水的树影和太阳方向上的长影仍较弱。
4. 实际跟随镜头从出生点 X≈9.23 m 滚过月门到林中 X≈48.96 m，432 次地面接触与上一版逐项一致。球前约 1.43 m 的慢滚也复核了 60 次地面接触。3 秒实录由 60 张真实运行帧编码并解码核对。

## 浅水镜像里的竹梢和亮天

[目标与同机位前后对比](Evidence/RainGardenApronCapturedSkyCompare.jpg) · [主捕捉源图及贴水侧视](Evidence/RainGardenApronCapturedSkySource.jpg) · [贴水滚动实录](Evidence/RainGardenApronCapturedSkyRoll.mp4)

1. 在同一主机位把右侧水面的取样点反投影到镜像源图。水面像素 (1500, 910) 的射线在 Y=715 cm 处约到 (2683, 715, 593) cm。镜像源图能看见竹梢，但中远水面的取样多落在暗枝和檐梁部分。分别尝试仅更新捕捉、增加平面镜像占比、单独增强镜像中天空亮部。
2. 复用原庭院竹网格。将 Tall bamboo at the east sky opening、Bamboo behind the east wall coping、Outer bamboo at the reflected garden corner 的竖向缩放改为 1.31、1.62、1.77。后排新放 Bamboo over the far east wall，坐标 (3210, 641, 3) cm，旋转  −37°，缩放 (0.51, 0.53, 1.66)，关闭碰撞和投影。将[捕捉脚本](../SourceArt/GateStudy/bake_apron_view.py)里的临时天空面移到 (3170, 715, 662) cm，宽高 2400 × 580 cm。每次捕捉完成后清除临时天空面，再进入下一张平面捕捉或立方体烘焙。
3. 在 M_ApronReflectionView 的镜像混合 Custom 节点，插入[亮天反射片段](../SourceArt/GateStudy/apron_captured_skylight.hlsl)。用清晰镜像的亮度保留竹梢剪影，用水深顶点色和有效投影范围控制补光。MI_ApronReflectionView 的 ApronCapturedSkylight 取 4.60，PlanarReflectionWeight 取 0.82，PlanarReflectionGain 取 19.2，ApronSkyOpeningGain 取 25，ApronCaptureDetail 取 1.08，RunoffEdgeCoverage 取 0.91。SM6 下复测可正常显示。
4. 同机位 1920 × 1080 图中，近水固定选区的 8 位亮度第 90 百分位由约 67 到 75，目标约 76。中段水迹由约 79 到 87，目标约 87。两个选区的中位值都被抬高，最亮的第 98 百分位仍低于目标，实拍仍显灰。近水可见细长竹影，中段水迹仍断续偏暗。贴水侧看变化较小。
5. 跟随镜头沿水边从 X≈14.20 m 滚至 19.40 m，62 个地面接触采样与同起点的前版逐项一致。全路线从出生点 X≈9.23 m 到林中 X≈48.96 m，432 个采样与上一版一致。实录由 62 张运行截图编码，解码时长 3.1 秒。

## 月门两侧竹枝的层次

[目标与同机位前后对比](Evidence/RainGardenGateBankBambooCompare.jpg) · [门槛与林径近景](Evidence/RainGardenGateBankBambooPlay.jpg) · [林中滚动实录](Evidence/RainGardenGateBankBambooRoll.mp4) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardGateBankBamboo.blend)

1. 结合已有的分组隐藏测试与当前截图，确认门侧竹叶一排排伸入洞口，压住了更远的树干。在[门侧竹组建模脚本](../SourceArt/GateStudy/courtyard_gate_bamboo.py)中沿用八根主竿的根位与弯曲。错开枝条高度和方位，将伸向道路一侧的枝条限制在 26–47 cm，向外保留 43–74 cm。单组叶片减少，长度、宽度和翘曲角度在相邻叶片间变化。
2. 将主竿和叶片 GLB 重导入 GateBamboo 下的两个原网格，使用原演员变换和材质。保留原有无碰撞设置以及独立的门槛投影竹枝。更新庭院、浅水平面和浅水立方体反射。
3. 在庭院、门槛和林径机位比较原光、林冠下回光、高位宽面光与林侧回光。后三档会提高部分近处叶片的亮度，并在庭院机位压暗远处林径。本次采用原光位。新版门洞中段选区的 8 位亮度中位值为约 82，上一版约 88，目标约 110。门洞内看得见更多连续的枝干，右侧一处树干和叶片仍偏亮，远端林径灰暗。
4. 用实际跟随镜头在林中从 X≈41.89 m 滚至 46.50 m，57 次地面接触均与同起点前版一致。实录由这次运行的 57 张画面编码、解码复核，共 2.85 秒。从出生点穿过月门到 X≈48.96 m 的 432 次接触也与上一版逐项一致。

## 从月门接入林径的地面回光

[目标与同机位前后对比](Evidence/RainGardenWoodlandWalkLampCompare.jpg) · [门槛和林中机位](Evidence/RainGardenWoodlandWalkLampPlay.jpg) · [林中滚动实录](Evidence/RainGardenWoodlandWalkLampRoll.mp4)

1. 固定庭院相机，按门槛后近处、中段和后段取样。先试林中较远的柔光，再把灯向月门一侧移，并比较低位侧掠和宽面光。最终选择覆盖更宽的光位，让门槛的亮斑有一段过渡到林中石板。
2. 在 Woodland wet slate 的网格组件 Lighting Channels 保留通道 0，并启用通道 2。新增矩形灯 Open canopy bounce on the woodland walk，只启用通道 2。灯设为 Movable，位置 (3970, −95, 352) cm，照向 (3570, 10, 4) cm。宽高取 510 × 275 cm，半径 1000 cm，强度 1125，线性色 (0.95, 0.98, 1.00)。镜面系数 0.065，关闭该灯的阴影，让原灯继续提供树影与门槛明暗。重拍庭院、浅水平面和浅水立方体反射。
3. 在 1920 × 1080 审片机位取 x945–986。林径中段 y389–401 的 8 位亮度中位值从约 50 到 100，目标约 97。再靠近门槛一段 y402–418 从约 48 到 75，目标约 95。门槛 y426–447 约 157，变化小于 1，目标约 128。门洞后方仍偏暗，右侧近树高光依然明显。
4. 独立游戏沿林径 X≈41.89–46.50 m 记录 57 次命中，路径与上一版一致。连续从出生点滚过月门到 X≈48.96 m 的 432 次接触也一致。林中实录以 20 帧每秒编码，解码核对 57 帧、2.85 秒。

## 花槽旁主断石和支撑碎石

[目标与同机位前后对比](Evidence/RainGardenSlateBeddingCompare.jpg) · [低机位与贴左试玩](Evidence/RainGardenSlateBeddingPlay.jpg) · [滚动实录](Evidence/RainGardenSlateBeddingRoll.mp4) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardFracturedSlate.blend)

1. 固定庭院主机位与左侧低机位。对照槽头、主石低缘和碎片与铺地的接触。保留原摆位和碰撞，将近镜头最明显的方块改成楔形。楔形高边朝向主石，两侧斜切，低边贴地。
2. 在[断石建模脚本](../SourceArt/GateStudy/courtyard_fractured_slate.py)中调整 fracture_offset 和 relief 的斜向断裂带。以不同坡度连接主石顶面两侧，在外轮廓加入缺口。将顶面与侧面第一圈对齐，避免拆分法线时露底。按约 1 微米的位置容差焊接检查 GLB 后，主石外沿的开放边从 140 条减到 0。新版主石与碎石都没有零面积三角面。
3. 重导原 CourtyardFracturedSlate 和 CourtyardFracturedSlateSupports，沿用原演员变换。近景试了原色、偏冷和两档浅灰，MI_FracturedSlate 的 CourtyardStoneTint 取线性 RGB (1.12, 1.14, 1.18)。更新庭院反射、两张浅水平面和浅水立方体反射。主石斜面与支撑块的接缝更容易看清，目标图的石块侧面仍更厚、矿物颗粒也更粗。
4. 贴左从 X≈14.53 m 到 21.11 m 记录 78 次地面接触，与旧版相同。改前改后的左右横向碰撞查询逐项一致。从出生点穿过月门到 X≈48.96 m 的 432 次接触同样一致。贴左实录以 20 帧每秒编码，共 3.9 秒。

## 雨庭檐梁和立柱的旧木色

[目标与同机位前后对比](Evidence/RainGardenWeatheredCedarCompare.jpg) · [仰视与东侧立柱](Evidence/RainGardenWeatheredCedarPlay.jpg) · [玩家跟随镜头实录](Evidence/RainGardenWeatheredCedarRoll.mp4)

1. 核对 Eave beam、Pergola rafter 与 Cedar post 的材质。Cedar post 原材质也被门后的树干引用。复制原三套扫描材质到 TargetFrame/CourtyardTimber，仅为庭院中两根纵梁、八根横檩与十根柱子更换材质实例。
2. 将[旧木颜色片段](../SourceArt/GateStudy/courtyard_weathered_cedar.hlsl)接到原 Base Color 输出后。保留扫描的纹理、法线和粗糙度输入，使用世界位置与木纹方向计算沿材拉长的褪色。粗糙度从原扫描结果向较哑光的一侧混合。纵梁、横檩、立柱的 TimberAxis 分别取世界 X、Y、Z。
3. 同机位试原色、轻度、中度和重度风化。统一调暗会让东侧立柱在阴影里失去细节。最终将 CedarWeathering 与 CedarTone 分别定为纵梁 (0.83, 0.86)、横檩 (0.95, 0.70)、立柱 (0.65, 1.54)。重新烘焙庭院、浅水平面以及浅水立方体反射。
4. 1920 × 1080 主机位上方木檩选区 x605–1289、y8–41 的 8 位亮度中位值从 74 收到 53，AI 目标约为 29。东侧立柱附近选区从 32 提到 39，目标约为 60。视角抬高后仍能辨认扫描木纹。目标中的梁边积灰、漆层剥蚀和屋外天空层次仍有差距。
5. 贴左通过的 78 次地面接触以及从出生点穿过月门进入林径的 432 次采样均与上一版逐项一致。3.9 秒实录由 78 张连续游戏截图编码并解码核对。

## 檐上阴云与月门林口天光

[仰视前后与林中实拍](Evidence/RainGardenOvercastBankPlay.jpg) · [目标与原主机位对比](Evidence/RainGardenOvercastBankCompare.jpg) · [林中滚动实录](Evidence/RainGardenOvercastBankRoll.mp4)

1. 固定主机位、仰视、东侧与林中机位。原亮斑来自天空材质的 forestHorizon。其高度遮罩先压低亮度，超过一定仰角又逐渐恢复，仰视时在瓦脊上方形成一团亮区。
2. 在 M_CourtyardOvercastSky 的 Emissive Custom 输出端接入[阴云片段](../SourceArt/GateStudy/courtyard_overcast_bank.hlsl)。以世界视线方向为坐标，混合三种尺度的三维噪声。用方向 Z 分量 0.086–0.257 在原林口天光与上部云层间渐变。天空地平线附近继续使用原有参数，云层无需依赖关卡内的面片。
3. 比较暗云、中间档和较亮档。在 MI_WoodlandSkyClouds 设置 CourtyardCloudBank 0.98 和 CourtyardCloudValue 1.52。重烘焙庭院立方体、浅水立方体和两张浅水平面镜像。仰视时亮斑选区 (x430–809, y160–379) 的 8 位亮度第 95 百分位从约 195 降到 79。东侧天空选区的中位值从 26 升到 53。庭院主机位林口选区的中位值约从 200 到 197，AI 目标约为 215，当前林口仍稍暗。目标只提供低机位画面，仰视云层是基于庭院雨后的延展。
4. 从林中 X≈41.89 m 到 46.50 m 的 57 次地面接触与同起点前版一致，2.85 秒实录按 20 帧每秒编码并解码核对。连续从出生点经过月门到 X≈48.96 m 的 432 次接触也与上一版逐项一致。

## 门前石板的烘焙竹影

[目标与同机位前后对比](Evidence/RainGardenSlateGateLeafCompare.jpg) · [门槛与东侧斜拍](Evidence/RainGardenSlateGateLeafPlay.jpg) · [门前慢滚实录](Evidence/RainGardenSlateGateLeafRoll.mp4)

1. 固定庭院、门槛、东侧三个机位试调门后两盏灯。挪灯主要改变门槛亮度，石路中线的湿膜亮带一直可见。保留正式灯位，将竹枝投影补进石板材质。
2. 运行[遮罩烘焙脚本](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)。分别从两盏灯的 25 个发光面位置，将已有竹竿、竹叶和门槛竹枝投影到 Z=2.5 cm 的近似地面。生成 1024 × 512 的双通道遮罩，纹理覆盖世界 X 17.4–27.4 m、Y −2.55–2.55 m。导入 T_CourtyardGateLeafShadow 时关闭 sRGB，压缩选择 Masks，寻址设为 Clamp。重复生成核对了文件哈希。
3. 在 M_WornSlateRain 接入[世界坐标采样片段](../SourceArt/GateStudy/slate_gate_leaf_mask.hlsl)。同一取样用于石面 Base Color 和[湿膜高光分支](../SourceArt/GateStudy/slate_gate_leaf_projection.hlsl)。保留球底接触遮罩。MI_WornSlateRain 中 SlateGateLeafProjection 取 0.91，SlateGateCrosslight 取 0.63。遮罩对应当前固定灯位和竹组，改动两者后需要重烘。重新烘焙现有的庭院和水面反射。
4. 在 1920 × 1080 同机位同一区域，遮挡较高的像素中位变化约 −4，低遮挡区域约 +1。竹影主要在门前侧面和少量石缝旁可辨。中线的实拍选区仍约 125，目标约 99，斜向长影也仍明显弱于参考。
5. 门前慢滚从 X≈20.25 m 到 21.68 m，60 次地面接触与同起点前版逐项一致。全路线 X≈9.23–48.96 m 的 432 个采样与上一版一致。慢滚实录用 60 个运行帧编码并解码核对，共 3 秒。

## 分离门前湿石的镜面亮带与湿膜

[目标与同机位前后对比](Evidence/RainGardenSlateDirectSpecularCompare.jpg) · [门槛镜面诊断与新版效果](Evidence/RainGardenSlateDirectSpecularPlay.jpg) · [门前慢滚实录](Evidence/RainGardenSlateDirectSpecularRoll.mp4)

1. 固定庭院和门槛机位。依次关闭整帧镜面、只关闭门后两盏灯的镜面、只关闭石面湿膜补光、将石板实例的 GateSpecular 试设为 0。门后两盏灯去掉镜面时，中线连续亮带明显变弱。关闭湿膜补光时，球前细碎的反光退去，中线仍在。
2. 通过动态参数试单独降低主灯、副灯与同时降低两盏灯。将 Sky opening reflected in the wet stone 的 Specular Scale 从 0.085 改为 0.042，将 Second canopy opening over the moon gate sill 从 0.025 改为 0.012。灯位、漫反射、投影和石板湿膜参数使用原设置。重烘焙庭院、浅水平面和浅水立方体反射。
3. 1920 × 1080 主机位的门前中线区域 (x870–1054, y501–564)，8 位亮度中位值从约 125 收到 106，目标图约 100。第 90 百分位从约 185 收到 152，目标约 158。球面中位值从约 97 到 96，球前石板的细反光仍可辨。目标中横跨石路的亮暗范围更宽，中线两侧仍偏暗。
4. 独立游戏从 X≈20.25 m 慢滚到 21.68 m，60 次地面接触与前版一致。全路线从出生点 X≈9.23 m 经过月门到 X≈48.96 m，432 次采样也与前版逐项一致。慢滚实录由 60 个连续游戏帧编码并解码核对，共 3 秒。

## 月门前东侧石板的回光

[目标与同机位前后对比](Evidence/RainGardenPavingSkySpreadCompare.jpg) · [近处与贴水机位](Evidence/RainGardenPavingSkySpreadPlay.jpg) · [门前慢滚实录](Evidence/RainGardenPavingSkySpreadRoll.mp4)

1. 用审片相机的视线和地面高程反算选区。屏幕 (1140, 533) 对应约 (2183, 149, 2.5) cm，位于门前右侧。试推前原东侧回光灯时，前景积水变暗。随后保留原东侧灯位，单独试门前的低位与高位回光。
2. 新矩形灯 Open sky return beside the east gate apron 放在 (2260, 267, 238) cm，照向 (2140, 175, 5) cm。源尺寸 348 × 230 cm，半径 600 cm，强度 390，线性 RGB (0.90, 0.95, 1.00)。镜面系数取 0、关闭投影，使用门后原灯提供的主要石缝和球底明暗。重烘焙浅水平面与立方体反射，复拍庭院主机位、近机位和贴水侧机位。
3. 在 1920 × 1080 主机位，右侧石面选区 x1050–1199、y499–559 的 8 位亮度中位值从约 77 到 98，目标约 101。中线从 106 到 113，仍高于目标约 100。球面中位值约为 96。东槽的一簇竹叶被额外提亮，测试三档矩形灯遮光板后仍可见。近处左右石板的高光强度和目标仍有差距。
4. 门前 X≈20.25–21.68 m 慢滚的 60 个接触采样、贴水 X≈14.20–19.40 m 的 62 个接触采样、出生点至林中 X≈48.96 m 的 432 个接触采样，分别与同路线前版逐项一致。慢滚实录由 60 个连续游戏帧编码并解码核对，共 3 秒。

## 让东侧回光避开竹叶

[目标与同机位前后对比](Evidence/RainGardenApronReceiverCompare.jpg) · [门前和贴水实拍](Evidence/RainGardenApronReceiverPlay.jpg) · [门前慢滚](Evidence/RainGardenApronReceiverRoll.mp4)

1. 在独立游戏中，分别试了通道 0、1、2。通道 0 下东槽竹叶有聚成一团的亮斑。让石板接入通道 2 时，墙脚和石缝响应更重。选用通道 1，确认兼用通道 1 的檐瓦和瓷球在三个机位上的表现。
2. 将 Open sky return beside the east gate apron 的 Lighting Channels 设为仅通道 1。在 Worn slate flags from entry to moon gate 的静态网格组件启用通道 0 和 1。重新烘焙庭院、浅水立方体和两张平面反射。
3. 1920 × 1080 审片机位的东槽竹组选区 (x1290–1467, y300–439)，亮度第 90 百分位从 115 降到 66，目标约 75。右侧石板的中位值从约 98 到 101，目标约 101。竹组暗部比目标更深，中线中位值约 119，仍高于目标约 100。
4. 门前慢滚 X≈20.25–21.68 m 的 60 次地面接触，以及出生点至林径 X≈48.96 m 的 432 次接触，分别与上版逐项一致。3 秒慢滚录像解码核对为 60 帧。

## 收窄月门前东侧补光

[目标与同机位前后对比](Evidence/RainGardenApronFalloffCompare.jpg) · [门前与贴水视角](Evidence/RainGardenApronFalloffPlay.jpg) · [门前慢滚实录](Evidence/RainGardenApronFalloffRoll.mp4)

1. 固定主机位、门前和贴水机位，在独立游戏里比较现状、关灯和三个较近的灯位。关灯让中线亮度接近参考，但右侧石面明显变暗。选择靠东而且较低的方案，把更多补光留在靠花槽的一侧。
2. 在关卡选中 Open sky return beside the east gate apron。位置从 (2260, 267, 238) 改到 (2220, 240, 145) cm，朝向 (2155, 176, 5) cm。源宽高设为 178 × 112 cm，衰减半径 325 cm，强度 245。保留仅通道 1、镜面系数 0 和关闭阴影的设置。重烘庭院立方体、浅水立方体与两张浅水平面镜像。
3. 在 1920 × 1080 主机位比较 8 位亮度中位值。中线 x870–1054、y501–564 从 119 降到 107，目标约 100。右侧 x1050–1199、y499–559 从 101 降到 98，目标约 101。右侧局部反射仍偏弱，左侧地面和竹丛也略暗了一点。参考图的门外来光展开得更宽，横跨石板的斜向枝影更清楚。
4. 正常跟随镜头下，门前 X≈20.25–21.68 m 的 60 次地面接触与前版逐项相同。从出生点经月门滚至林径 X≈48.96 m 的 432 次接触也相同。慢滚实录为 20 帧每秒，解码核对 60 帧。

## 分层检查浅水里的蓝灰底与竹影

[积水层开关对照](Evidence/RainGardenApronWaterLayerIsolation.jpg) · [铺地层开关对照](Evidence/RainGardenApronSlateLayerIsolation.jpg)

1. 在独立游戏固定审片机位与贴水侧机位。将 Still rain on right side of gate apron 和 Pooled rain 分别设为 Hidden in Game，再一起隐藏。只改可见性，不动碰撞。平面镜像消失时，两处竹影消失，但近处带石纹的蓝灰块仍在。单独隐藏 Pooled rain 在两个测试机位都未去掉蓝灰块。
2. 分别试隐主铺地 Worn slate flags from entry to moon gate，以及 Path foundation follows the apron basins 与 Recessed mineral joints under the slate。主铺地隐藏后能看见大片下层地面，固定地面细节也失去参照。隐藏基础和填缝时蓝灰块依然可见。目前确认镜像层与蓝灰底可以分开排查，蓝灰底的具体材质或网格仍待验证。
3. 扩大并移低镜像捕捉中的临时天空面后，捕捉图的亮面变宽，但 1920 × 1080 主机位近水选区 x1480–1659、y932–1070 的 8 位亮度第 90 百分位只由 63.9 到 64.4，目标约 75.6。提高镜像增益、调整深度渐隐或减少水面破碎度，也未补出目标中的清晰亮斑。试验资产已恢复到此前已验证的版本。
4. 扩大镜像捕捉的试验中，贴水 X≈14.20–19.40 m 的 62 次地面接触与前版逐项一致，从出生点至林径 X≈48.96 m 的 432 次接触也一致。分层截图来自恢复后的工程，用运行时隐藏做对照。

## 清掉从新石板下露出的旧铺路网格

[目标与同机位前后对比](Evidence/RainGardenApronOldPaverCompare.jpg) · [贴水与门前近景](Evidence/RainGardenApronOldPaverPlay.jpg) · [贴水滚动实录](Evidence/RainGardenApronOldPaverRoll.mp4)

1. 保持主相机不动，列出蓝灰块下方与画面投影相交的 Primitive Components。先按组隐藏，再单独隐藏 Paver_08_3。该网格仍使用旧铺地 M_Flags。关闭这一块后，近处蓝灰边缘和内部的浅色石纹消失，原来的竹影依然可辨。
2. 在 L_RainGardenTarget 的 Outliner 找到 Paver_08_3，勾选 Actor Hidden In Game。该演员原本已无碰撞，继续保留原碰撞设置。保存后重新烘焙庭院立方体、浅水立方体与两张平面镜像。
3. 1920 × 1080 主机位固定选区 x1480–1664、y866–1024，B−R 的 8 位分量均值从 −3.2 变为 −5.6，目标约 −9.7。近处旧色块退掉后，亮度第 90 百分位也从约 73 降到 62，目标约 79。现在能沿新石板接缝读到水边，反射的亮天仍偏弱，门前近机位也还有一小处偏蓝。
4. 跟随镜头贴水从 X≈14.20 m 滚到 19.40 m，62 次地面接触与同起点前版逐项一致。从出生点过月门到林径 X≈48.96 m 的 432 次地面接触也一致。贴水实录解码核对 62 帧，20 帧每秒。

## 去掉门前漏出的旧石板并恢复水中天光

[目标与同机位前后对比](Evidence/RainGardenApronNearFinishCompare.jpg) · [门前近景与贴水机位](Evidence/RainGardenApronNearFinishPlay.jpg) · [贴水滚动实录](Evidence/RainGardenApronNearFinishRoll.mp4)

1. 固定门前近机位。分组隐藏旧铺路组件后，逐一检查同一区域的六个旧演员。只有 Paver_10_2 单独隐藏时，靠右侧水边的蓝灰小块消失。在 L_RainGardenTarget 勾选该演员的 Actor Hidden In Game。该演员原本没有碰撞。
2. 在 MI_ApronReflectionView，将 ApronHighlightKnee 从 0.87 提到 2.05，ApronHighlightCompression 从 0.98 降到 0.20，ApronPlanarMip 从 0.16 降到 0.06，ApronCapturedSkylight 从 4.60 提到 7.30。高光压缩开始得更晚，采样也略清晰。用庭院主机位、门前近看和侧视排除上限太高时连成一片的反光。保存后重烘焙庭院、浅水立方体和两张平面镜像。
3. 主机位 x1480–1664、y866–1024 的 8 位亮度第 90 百分位从约 62 到 77，目标约 79。该局部接近目标亮度。门前近看时，一段天光仍连成偏软的亮带，目标图可辨认出更多分开的清晰倒影。
4. 正常跟随镜头贴水滚动的 62 次地面接触记录与前版一致，出生点经月门到林径的 432 次也一致。贴水实录由运行帧编码，解码复核 62 帧，20 帧每秒。

## 抬高月门后林径的柔光

[目标与同机位前后对比](Evidence/RainGardenGladeHighFrontCompare.jpg) · [林中与门槛实拍](Evidence/RainGardenGladeHighFrontPlay.jpg)

1. 从庭院和林中固定视角分别检查旧挡墙、雾、低植被和远景地面。End wall 已隐藏。在运行时关闭局部雾会让后排更暗。单独隐藏低植被或远景地面也没有让门洞中间的横向暗带消失。
2. 比较高位前照、高位后照和两层补光。后照偏强时，林中植被颜色过亮，远处失去雾的层次。选择高位前照，将 Diffuse skylight above the woodland clearing 移到 (3780, −82, 595) cm，朝向 (4250, 10, 70) cm。光源宽高 630 × 370 cm，衰减半径 1700 cm，强度 1630，镜面系数 0.01，关闭这盏灯的投影。重烘庭院、浅水立方体和两张平面镜像。
3. 1920 × 1080 审片机位的林径中线 x945–986、y402–418，8 位亮度中位值由约 68 到 80，目标约 95。更深一格 y389–401 从约 91 到 112，略亮于目标的 97。再往后 y373–388 仍约 68，目标约 106。林中可辨认更多左侧竹竿和植被，最远端的暗带、偏粗的前排树干和右侧树干的强高光仍有差距。
4. 从出生点经月门到林径 X≈48.96 m 的 432 次地面接触与上版逐项一致。单独从林中起步的一次测试偏进右侧植被，57 次地面查询均命中，但镜头被近处枝干挡住。

## 把门槛灯移到右侧树枝下方

[目标与同机位前后对比](Evidence/RainGardenGladeUnderBranchCompare.jpg) · [过门及林中机位](Evidence/RainGardenGladeUnderBranchPlay.jpg) · [林中滚动实录](Evidence/RainGardenGladeUnderBranchRoll.mp4)

1. 固定庭院和门槛机位，分别关闭门后两盏灯、林中前后补光和全局镜面。关闭第二盏门槛灯时，右树干和叶片上的尖亮斑退下。只关镜面时亮斑仍在。比较直接减光、两个低灯位和枝条下方灯位后，选用最后一档。
2. 在 L_RainGardenTarget 将 Second canopy opening over the moon gate sill 移至 (3020, 90, 158) cm，朝向 (2130, 61, 0) cm。灯面 85 × 53 cm，强度 850，遮光板角度 63°、长度 41 cm。重烘庭院、浅水立方体及两张平面镜像。首次保存用了错误的强度 185，已更正并按 850 重新保存、烘焙和复测。
3. 主机位可读出右树干和细枝的轮廓，原白色亮斑消失。1920 × 1080 主机位门槛选区 x945–986、y426–447 的亮度中位值从约 140 升到 147，仍比目标的 128 亮。门洞深处同列 y373–388 从约 68 到 70，目标约 106。目标的树阵纵深与横跨门前的树影仍需打磨。
4. 林中短录通过控制器屏蔽外部视角输入，保留游戏跟随相机。57 次地面接触与林中直行基线逐项一致，录像解码核对为 57 帧、20 帧每秒。起点到林径 X≈48.96 m 的 432 次地面接触也与上版逐项一致。

## 压低门槛光并照出后排灌木

[目标与同机位前后对比](Evidence/RainGardenGladeDeepBounceCompare.jpg) · [门槛与林中实拍](Evidence/RainGardenGladeDeepBouncePlay.jpg) · [林中滚动实录](Evidence/RainGardenGladeDeepBounceRoll.mp4)

1. 用庭院、门槛与林中三处相机比较雾的位置和发光强度。把发光雾移远会让庭院机位里的后排暗下去。沿用原局部雾参数，改用柔光照后排实体灌木。
2. 把 Second canopy opening over the moon gate sill 的强度由 850 调到 515。将 Glade rear skylight 移到 (5720, −90, 299) cm，照向 (5420, −12, 69) cm，衰减半径 1020 cm，强度 1360，关闭该灯阴影。保存后重烘环境立方体、浅水立方体与两份平面反射。
3. 在 1920 × 1080 主机位，门槛 x945–986、y426–447 的亮度中位值由约 147 到 132，目标约 128。后排灌木同列 y350–369 由约 77 到 98，目标约 112。两区之间的暗带 y373–388 仍约 69，目标约 106。进到林中后，后排绿叶比目标更显眼。
4. 林中短录 57 次地面接触与前版一致。首次全程测试受视角偏移影响，采样数量与基线不同。关闭测试会话外部视角输入后重跑，从出生点至林径 X≈48.96 m 的 432 次接触记录与基线逐项一致。林中实录按 20 帧每秒编码并解码复核。

## 按当前灯位重烘门前竹影

[目标及同机位前后对比](Evidence/RainGardenGateShadowUpdatedCompare.jpg) · [门槛与林中视角](Evidence/RainGardenGateShadowUpdatedPlay.jpg) · [门前慢滚实录](Evidence/RainGardenGateShadowUpdatedRoll.mp4)

1. 核对关卡灯位和[竹影烘焙脚本](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)，发现第二通道沿用移动前的灯位。脚本现在用两盏灯各自的实际位置、朝向和尺寸，沿各自发光面的局部横向与纵向采样，再将竹枝投到石板高度。
2. 运行脚本，重导 T_CourtyardGateLeafShadow，使用 Masks 压缩、关闭 sRGB、两轴 Clamp。沿用石板材质中连接 Base Color 和湿膜的遮罩输入，重烘庭院、浅水立方体及两张平面镜像。
3. 第二通道遮挡值大于 30 的像素从 87,864 减至 5,650，反映了新灯处于枝条下方的情况。游戏主机位右侧石板的 x1125–1269、y490–594，约 12% 的像素亮度变化超过 5 个 8 位级别。石路中线变化更小，参考中的横跨长枝影仍缺失。
4. 门前 X≈20.25–21.68 m 慢滚的 60 次地面接触和从出生点至林径 X≈48.96 m 的 432 次接触，均与同路线基线逐项一致。录像由实机逐帧捕捉，解码核对 60 帧。

## 给门前石路加上斜跨石板的长枝影

[目标与同机位前后对比](Evidence/RainGardenGateObliqueCanopyCompare.jpg) · [游戏画面差异图](Evidence/RainGardenGateObliqueCanopyDifference.png) · [门前慢滚实录](Evidence/RainGardenGateObliqueCanopyRoll.mp4)

1. 用[竹影烘焙脚本](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)读取门左侧的竹竿与枝叶网格。以左后方天空开口作为美术假设，将网格投影至 Z≈2.5 cm。高度每增加 1 m，投影向入口方向延长 2.43 m，向右移 1.41 m。选用本图蓝通道存储此投影，沿用原两盏灯的红、绿通道。
2. 重导 T_CourtyardGateLeafShadow。在 M_WornSlateRain 的[世界坐标采样节点](../SourceArt/GateStudy/slate_gate_leaf_mask.hlsl)读出蓝通道，沿世界 X 在 18.4–20.1 m 渐入、23.85–25.5 m 渐出，和原有遮挡一起影响石面底色与湿膜。重烘庭院、浅水立方体和两份平面镜像。
3. 1920 × 1080 主机位 x580–1339、y435–779 的像素差异图放大了亮度变化。红色表示变暗，绿色表示变亮。7,841 个像素暗了至少 5 个 8 位亮度级别。可见的新增枝影主要位于门前中右部，目标图中的背景来光仍应照得更宽。
4. 门前慢滚 60 次地面接触和穿门至林径的 432 次接触均与各自基线逐项一致。实录按 20 帧每秒编码并解码核对。

## 把门前石面回光向两侧铺开

[目标与同机位前后对比](Evidence/RainGardenApronLightSpreadCompare.jpg) · [近景与林中机位](Evidence/RainGardenApronLightSpreadPlay.jpg) · [门前慢滚实录](Evidence/RainGardenApronLightSpreadRoll.mp4)

1. 在 M_WornSlateRain 的湿膜 Custom 节点换入[新版回光片段](../SourceArt/GateStudy/slate_gate_leaf_projection.hlsl)。用世界坐标控制斜向回光的落点，沿石板横向渐隐。湿膜粗细由现有石面颗粒和湿润遮罩调制，沿用已烘的竹影及球底接触遮罩。
2. 固定庭院主机位、门槛与贴水机位，分别试 SlateGateCrosslight 的 0.63、1.15、1.85 和 2.8。最高档让中线更亮。选 1.85，写入 MI_WornSlateRain 后重烘庭院、浅水立方体和两张平面镜像。
3. 同一主机位的左侧选区 x670–849、y483–571 亮度中位值从约 67 升至 75，目标约 79。右侧从 93 到 95，目标约 99。中线从 106 到 110，仍高于目标的 100。整体范围 x650–1264、y525–654 仅从 70 升到 72，目标约 91，目标的来光覆盖面仍更宽。
4. 门前慢滚的 60 次地面接触和出生点穿过月门至林径的 432 次接触均与同路线基线逐项一致。实录由游戏画面编码，解码核对 60 帧。

## 收窄月洞门石圈并补上内缘倒角

[目标与同机位前后对比](Evidence/RainGardenGateInnerReturnCompare.jpg) · [门洞近景](Evidence/RainGardenGateInnerReturnPlay.jpg) · [门前滚动](Evidence/RainGardenGateInnerReturnRoll.mp4) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardMoonGateMasonry.blend)

1. 在[建模脚本](../SourceArt/GateStudy/courtyard_moon_gate_masonry.py)中将外半径由 1.99 m 收至 1.94 m，沿用内半径 1.60 m。前后石脸各有 4.4 cm 的内缘过渡，内侧留约 5.6 cm 深的回折。把边缘噪声跨截面统一，使倒角沿石块连续。
2. Blender 应用倒角后按 0.015 mm 阈值清理底部退化边。GLB 导出复核石圈 10,628 个三角面、灰缝 980 个三角面，两者无零面积三角面。用原资产路径重导这两个网格并更新反射。实景碰撞继续由关卡里的原碰撞网格承担。
3. 固定主机位与门洞近机位对照。新版的门圈外沿更窄，内侧出现一圈窄倒角。仍使用原石材，石块色差、风化深浅和分缝的显眼程度与目标图有差距。
4. 门前慢滚的 60 次地面接触与前版一致。从出生点穿过月洞门至林径 X≈48.96 m 的 432 次接触也与前版一致。录像解码核对 60 帧。

## 给月洞门石券增加风化色差

[目标与同机位前后对比](Evidence/RainGardenGatePatinaCompare.jpg) · [门槛近看](Evidence/RainGardenGatePatinaPlay.jpg) · [门前慢滚](Evidence/RainGardenGatePatinaRoll.mp4)

1. 在 M_MoonGateDressedStone 的 Base Color 原输出后接入[石券风化片段](../SourceArt/GateStudy/moon_gate_stone_weathering.hlsl)。用世界坐标生成大块石色与较细的斑点，让变化可以跨过石缝。离得远时根据像素覆盖衰减细斑。按圆心高度 152 cm 和到圆心的距离压低内缘亮度。
2. 在庭院、门槛近景与东侧斜看比较 GatePatina 的 0、0.38、0.68 和 1.00。最重一档的深色块在近景偏抢眼。保留 0.68，并重新烘焙庭院、浅水立方体及两张平面镜像。
3. 门槛近景 x240–324、y257–414 选区的亮度第 10 百分位从约 45 到 38，中位值从约 66 到 61，第 90 百分位从约 74 到 72。暗部出现更多变化，亮处仍保留原石纹。目标的细颗粒和局部崩边比当前材质更丰富。
4. 门前慢滚 60 个地面接触、出生点穿过月洞门到林径的 432 个地面接触均与上一版逐项相同。慢滚录像按 20 帧每秒编码并解码核对。

## 在月洞门两侧墙脚补上潮痕与苔簇

[目标与同机位前后对比](Evidence/RainGardenGateWallfootCompare.jpg) · [左右墙脚近景](Evidence/RainGardenGateWallfootPlay.jpg) · [门前慢滚](Evidence/RainGardenGateWallfootRoll.mp4)

1. 在 M_MoonGateLimePlaster 的 Base Color 后接入[墙脚材质片段](../SourceArt/GateStudy/moon_gate_wallfoot_moss.hlsl)。复用工程已有的苔石扫描贴图，以世界高度限制潮痕范围。比较 WallfootMoss 的 0、0.38、0.68 和 1.0，单调材质对剪影影响很小。最终取 0.68，保留灰泥的原表面纹理。
2. 运行[墙根苔簇生成脚本](../SourceArt/GateStudy/courtyard_moon_gate_moss.py)。以 X=25.573 m 为灰泥前表面，沿门侧六个间断区域分布小苔簇。采样实际铺地 GLB 的高度，分别生成贴地和沿墙的小片。在 L_RainGardenTarget 以 (1550, 0, 0) cm 落位，使用 M_TroughFootMoss，关闭演员和网格碰撞。重烘立方体和两张平面镜像。
3. 相同近机位下，墙脚与石板的直线交界被几处实体苔簇打断。参考图的苔边更细、更散，当前近看部分苔簇仍偏深、偏硬。
4. 门前慢滚的 60 次接触与出生点经过月门至林径的 432 次接触均与上版逐项一致。慢滚录像解码核对为 60 帧。

## 球前石面的湿光过渡

[AI 目标与同机位前后对比](Evidence/RainGardenForegroundFilmCompare.jpg) · [门前慢滚实录](Evidence/RainGardenForegroundFilmRoll.mp4)

1. 打开 `M_WornSlateRain`，在 Emissive Color 的湿膜 Custom 节点更新[湿膜片段](../SourceArt/GateStudy/slate_patch_glints.hlsl)，从 Scalar Parameter 节点接入 `SlateForegroundFilm`。湿光沿世界坐标渐退，由原石面纹理、湿度与石板边缘遮罩调制。石缝保留原明暗，球底继续使用接触遮蔽。
2. 在 `MI_WornSlateRain` 分别测试 0、0.36、0.69 和 1.0。只减亮斑的试拍让石面更暗，最终取湿膜 1.0。主机位球前选区 x845–1198、y760–1068 的亮度中位值从约 77 到 83，目标约 88。第 90 百分位从约 99 到 106，目标约 138。门外来光的横向覆盖和浅水里的竹影仍有差距。
3. 保存实例后更新环境立方体与浅水平面镜像。用 [同机位复拍入口](../CaptureRainGardenTarget.cmd) 启动 UE 单独运行实例。它读取地图里的审片相机，截取 1920 × 1080 游戏画面，在 `Saved/Screenshots/RainGardenTarget` 的独立子目录保存 PNG、相机参数和运行日志。命令行加 `/quiet` 可只输出文件路径。普通试玩仍使用跟随相机。
4. 在游戏里从 X≈15.90 m 慢滚至 17.32 m。平均水平速度 0.48 m/s，60 次射线采样的球心到石面距离为 25.0–25.8 cm。实录为 720p、20 fps，共 60 帧。另从出生点滚过月洞门至林径 X≈48.96 m，432 次采样与上一版相同。

## 让门外来光在门槛两侧展开

[AI 目标与同机位前后对比](Evidence/RainGardenGateCrosslightCompare.jpg) · [慢滚实录](Evidence/RainGardenGateCrosslightRoll.mp4) · [正常跟随相机穿门](Evidence/RainGardenGateCrosslightPlay.jpg)

1. 展开 `Target frame/10 Light through the moon gate`。将 `Sky opening reflected in the wet stone` 移到 (3090, 77, 243) cm，朝向 (1960, 125, 0) cm，光源宽高 120 × 62 cm，强度 1300。将 `Second canopy opening over the moon gate sill` 移到 (3000, −97, 208) cm，朝向 (1930, −130, 0) cm，光源宽高 142 × 92 cm，强度 2380。沿用原光衰减范围、强度单位、阴影与镜面系数。
2. 先试单灯移位，再试两灯分开。单灯向左移时右侧变暗。两灯分开后，较强的一档在水边形成突出的亮斑，保留更平衡的灯位。调大光源后用近机位检查竹影边缘，以及接近门槛时石缝是否清楚。
3. 重烘焙立方体反射与浅水镜像，用项目复拍入口确认同一相机和球位。主机位左侧选区 x655–909、y496–590 的亮度第 90 百分位约从 94 到 122，目标约 145。右侧 x1015–1249、y495–586 从约 115 到 134，目标约 150。门洞内中位亮度约从 82 到 95，目标约 105。门内阴影仍比目标整齐，球前湿石也比目标暗。
4. 另用正常时钟和跟随相机，从出生点按 W 越过月门，滚到林径 X≈45.9 m 后按 S 制动。关闭相机外部转向输入后，在门前重拍慢滚，检查球底、门槛附近的石缝和随视角变化的反光。

## 提亮近水中竹枝之间的天光

[目标与同机位前后对比](Evidence/RainGardenApronBambooContrastCompare.jpg) · [贴水跟随实录](Evidence/RainGardenApronBambooContrastRoll.mp4)

1. 打开 `M_ApronReflectionView` 的 Emissive 平面投影 Custom 节点，在最终掠射角权重前接入[亮天间隙片段](../SourceArt/GateStudy/apron_reflection_bamboo_contrast.hlsl)，把 `ApronBambooContrast` 接到同名标量参数。用清晰捕捉的亮度减去一部分局部模糊亮度来提取天光间隙。水深、投影覆盖和朝向限制补入范围。
2. 先试直接加强局部明暗，效果很弱。再在主机位、贴水侧视和近门位置比较捕捉亮部的增益及现有天空补光。实例保留 `ApronBambooContrast` 6.5，`ApronSkyOpeningGain` 从 25 调到 17。
3. 1920 × 1080 同机位，近水选区 x1480–1664、y866–1024 的亮度第 98 百分位从约 81 到 86，目标约 92。中段选区 x1084–1325、y520–674 从约 119 到 120，目标约 169。中段仍缺明晰的倒影形状，后续应优先检查积水轮廓和捕捉里枝叶与天空的相对位置。
4. 用正常跟随相机沿右侧贴水从 X≈14.20 m 滚到 19.37 m，在固定仿真步长下截取 61 帧。球心到下方地面的射线距离约 25.0–25.4 cm，录像以 720p、20 帧每秒编码并解码复核。场景与捕捉源图沿用上轮版本。

## 让右侧积水占据石板低处

[目标与同机位前后对比](Evidence/RainGardenEastRainBasinsCompare.jpg) · [贴水跟随实录](Evidence/RainGardenEastRainBasinsRoll.mp4)

1. 从[积水生成脚本](../SourceArt/GateStudy/courtyard_east_rain_basins.py)的 `POOLS` 修改四个低处。脚本按世界坐标压低现有石板和填缝，最大 1.8 cm，Y≤1.87 m 的顶点高度保持原值。可以在 Blender 导入生成的石板、填缝和水面 GLB，切侧视核对高度关系。
2. 水面仍使用同一水位，通过实际石面高度裁切。由网格顶点 Alpha 提供水深，再从水面范围烘出潮湿石边遮罩。水面三角形总面积由 3.26 增至 4.58 m²。UE 中在原演员上替换三个视觉网格，导入遮罩时关闭 sRGB，再连接到 `M_WornSlateRain` 的潮湿石边节点。原路面碰撞承担滚动，视觉凹处与碰撞表面可能存在厘米级差值。
3. 用主审片、贴水和门槛三机位试拍。确认静态关卡后重烘立方体和两张平面镜像。中段水面比上版更靠右，斜看能辨认一段竹竿反射。主机位亮部仍偏灰蓝，中段固定选区的第 98 百分位从约 120 降到 116，目标约 169。拓宽了水形，亮度差距仍在。
4. 以跟随相机沿两条贴水路线各滚约 5.1 m。两趟各 62 次向下检测都命中，球心到碰撞表面的距离为 25.0–26.7 cm。实录选用较靠主路的一趟，解码复核 62 帧。另从出生点沿中路穿门到林径，432 次采样与同一路线的基线逐项相同。

## 用两处亮天覆盖近水与中段积水

[目标与同机位前后对比](Evidence/RainGardenApronSplitSkyCompare.jpg) · [贴水跟随实录](Evidence/RainGardenApronSplitSkyRoll.mp4)

1. 从镜像相机向积水中点延长射线，检查它越过东墙时的高度。以约 (1779, 230, 0.27) cm 的中段水点为例，射线在 Y=690 cm 到达约 (2937, 690, 354) cm，落在原高处背景羽化边的下方。
2. 在[反射烘焙脚本](../SourceArt/GateStudy/bake_apron_view.py)的 `DIFFUSE_SKY_SLOTS` 中保留高处面片，新增中心 (3375, 690, 435) cm、宽高 2000 × 450 cm 的面片，沿用 `M_ApronDiffuseSkySlot`。两张反射各自烘焙，随后销毁临时背景。试过整体下移，导致近水明显变暗，最终采用双面片。
3. 固定相机、球位和水深。中段选区 x1350–1497、y633–719 的亮度第 98 百分位从约 79 到 100，目标约 176。近水选区从约 84 到 83，门边的另一段基本持平。局部能看见枝间亮天，亮面连贯程度仍有差距。随玩家离开两套平面捕捉范围，水材质逐步使用原立方体反射。
4. 用跟随相机沿浅水滚过约 5.2 m，62 次向下查询均命中，球心到碰撞面的距离为 25.0–26.6 cm。录像解码复核 62 帧。贴水轨迹与上一轮有横向偏差，因此只用固定机位图比较倒影强度。

## 错开月门后两侧近树

[目标与同机位前后对比](Evidence/RainGardenStaggeredBanksCompare.jpg) · [门前、门槛与林中试拍](Evidence/RainGardenStaggeredBanksViews.jpg) · [林中滚动实录](Evidence/RainGardenStaggeredBanksRoll.mp4)

1. 在游戏里固定审片机位，分组隐藏竹林、树冠和阔叶树干。门边最粗的几根来自 `Window broadleaf trunks`。单独隐藏近处幼树，对这些树干的剪影影响较小。
2. 运行[林缘建模脚本](../SourceArt/GateStudy/courtyard_woodland_window_trees.py)的 `--staggered`。将入口林缘由 7 棵改成 10 棵，单根基部半径区间从 10.5–16.4 cm 缩为 6.0–8.6 cm。树根在两侧分组错开，按地形取落点。每棵的上部弯曲同时应用到树干、树枝和叶片。生成的 GLB 可在 Blender 中叠合检查。
3. 在原关卡演员上替换树干与枝冠两个网格，沿用材质和无碰撞设置。更新反射后从庭院、门槛和林中检查。门洞边的粗暗轮廓变细，能看见更多前后分开的树干。目标图里的树冠更连续，UE 中央仍露出一组偏直、偏密的裸枝，林径远端也更暗。
4. 林中跟随视角滚过 X≈31.00–36.12 m，62 次地面检测均命中。最后一次截图请求与退出同帧，录像保留连续落盘且完成解码验证的 61 帧。整段出生点至月门、林径 X≈48.96 m 的 432 次地面查询均命中。林中实录仍有几片靠近相机的叶子短暂扫过画面，需进一步清理摄像机通道。

## 收回伸入跟随镜头的两条竹枝

[相同滚动帧前后对比](Evidence/RainGardenGateCameraClearanceCompare.jpg) · [林中跟随实录](Evidence/RainGardenGateCameraClearanceRoll.mp4)

1. 沿中线滚到出现遮挡的一帧。冻结当时的跟随相机，分别隐藏 `Gate light sparse leaf sprays` 和 `Gate light bamboo twigs`。只隐藏叶片时，大亮叶消失，但仍有细枝横过左下。两者同时隐藏，原遮挡消失。
2. 用[竹枝脚本](../SourceArt/GateStudy/courtyard_gate_light_sprays.py)缩短两条竹枝的向内延伸，调整小侧枝和叶片长度。根部仍用原位置。重新导入原有两份网格，最靠近中线的叶尖在 Y≈−62 cm。按当前两盏灯的实际灯位、朝向和尺寸，[重烘竹影](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)，再更新环境与水面反射。
3. 同一跟随路线 X≈31.00–36.12 m 的 62 个地面采样与上版逐项相同。旧版横过画面的亮叶与细枝在新版同帧消失，少量叶片仍留在画面边缘。截图等待渲染线程写完后退出，实录解码复核 62 帧。另从出生点穿过月门到林径 X≈48.96 m，432 次地面查询全命中。

## 门洞中央的远景枝冠

[AI 目标与同机位前后对比](Evidence/RainGardenLayeredGladeCompare.jpg) · [门槛与林中试拍](Evidence/RainGardenLayeredGladeViews.jpg) · [林径跟随实录](Evidence/RainGardenLayeredGladeRoll.mp4)

1. 在同一审片机位分组隐藏远林枝干，确认 `Glade forked trunks` 是天空下细枝交叠的主要来源之一。隐藏两侧近树时，门洞边缘的变化更大。
2. 运行[远林生成脚本](../SourceArt/GateStudy/courtyard_distant_glade.py)的 `--layered`。把 9 棵远树错开，调整各棵高度与纵深，主枝总数由 90 减至 59。在 Blender 导入生成的枝干、树冠与低灌木三个 GLB，可检查叶片是否仍贴枝等。原有树冠生成器使用默认参数时，顶点、三角面、UV 和颜色与原版逐项相同。
3. 在原三个远林演员上替换网格，保留当前位置、材质与无碰撞设置，更新环境和浅水反射。主机位中央的细枝更疏，远处有一层较低的树冠。目标图的远林还更透亮，旧林径横向暗带在实拍中仍可见。移动网格的三机位试拍中记录过一次虚拟阴影贴图队列警告，保存后的复拍和跟随实录未记录同项警告。
4. 林中跟随镜头覆盖 X≈41.89–46.50 m，57 次地面查询均命中，录像解码复核 57 帧。一次固定步长的全程测试在到达远林前已有横向偏差，但仍滚过月门到 X≈48.98 m，405 次查询均命中。另用正常时钟从出生点滚过月门，在 X≈45.9 m 输入 S 制动，最终停在林径 X≈45.44 m。

## 补上林径中远段的柔光

[AI 目标与同机位前后对比](Evidence/RainGardenForestCanopyBounceCompare.jpg) · [林径跟随实录](Evidence/RainGardenForestCanopyBounceRoll.mp4)

1. 从 77° 主机位将门洞中央暗处反投影到林径平面。近似高度 Z=8 cm 时，画面第 373–387 行对应世界 X≈42–50 m。围绕这一段试拍高位宽光、较弱补光和低位窄光，另在两个林中机位检查是否露出明显的光斑边界。
2. 在 `Target frame/03 Woodland beyond the gate/Distant glade` 添加 `Soft sky return along the middle woodland walk`。矩形灯位置 (4525, −66, 526) cm，朝向 (4460, 0, 10) cm。宽高 530 × 330 cm，衰减半径 1080 cm，强度 850，镜面系数 0.04，关闭补光投影。保留两侧树影，再更新环境和两处水面反射。
3. 同机位 x945–985、y373–387 固定选区的亮度中位值约从 76 到 97，目标约 106。靠门槛的选区仍约 172，目标约 127。更深处的石路容易辨认一些，近门的亮暗落差和门外斜向竹影仍需继续调整。
4. 跟随相机复测 X≈41.89–46.50 m，57 次地面查询均命中，球心到碰撞面约 25 cm。录像解码核对 57 帧。另用正常时钟从出生点穿过月门，在林径制动并停在 X≈45.57 m。走进林中后，石路末端仍在林地前突然截止，目标图的远景过渡更自然。

## 压低门槛上的直射亮带

[同机位前后对比](Evidence/RainGardenThresholdBalanceCompare.jpg) · [林径跟随实录](Evidence/RainGardenThresholdBalanceRoll.mp4)

1. 在庭院、月门内侧和林径入口三个游戏机位比较弱化两盏门外矩形灯的三种比例。移到门内时，额外检查瓷球轮廓、两侧黄绿地表和亮暗交界。
2. 把 `Sky opening reflected in the wet stone` 强度从 1300 调到 806，把 `Second canopy opening over the moon gate sill` 从 2380 调到 1285.2。沿用两灯原有的角度、发光面积和阴影设置，更新立方体及两张平面反射。
3. 1920 × 1080 实拍里，门槛选区 x945–985、y426–446 的亮度中位值从约 172 降到 136，目标约 127。庭院门前的斜光也变弱，选区 x790–1209、y484–584 的第 90 百分位从约 148 降到 129，目标约 156。需要单独恢复庭院侧的斜光。
4. 跟随相机在林中滚过约 5.1 m，62 次地面查询均命中，录像解码核对 62 帧。灯位试拍有一次虚拟阴影贴图队列警告，保存后的主机位复拍与滚动日志未出现同项警告。

## 补回庭院侧的斜向湿光

[同机位前后对比](Evidence/RainGardenRestoredApronCrosslightCompare.jpg) · [庭院跟随实录](Evidence/RainGardenRestoredApronCrosslightRoll.mp4)

1. 在 `MI_WornSlateRain` 依次比较 `SlateGateCrosslight` 的 1.85、3.25、5.5 和 8.0。在主机位、门槛近看和庭院右侧复拍。8.0 时近看斑纹过强，采用 5.5，再重烘反射。
2. 湿光沿用石材中受烘焙竹影和湿度限制的区域。在 x790–1209、y484–584 的主机位选区，亮度第 90 百分位约从 129 到 141，目标约 156；门槛选区的中位值约为 135。亮区里仍可读到石缝，目标图的枝影方向和亮暗分布仍有差距。
3. 跟随相机沿庭院石路滚过约 7.7 m，91 次向下查询均命中，球心到碰撞面的距离约 25.0–25.8 cm。实录解码核对 91 帧。

## 把门前斜光从西侧引入

[目标与同机位前后对比](Evidence/RainGardenGateBranchBeamCompare.jpg) · [穿过月门的跟随实录](Evidence/RainGardenGateBranchBeamRoll.mp4)

1. 在庭院主机位和门前斜看机位，分别试拍原灯、偏西、偏东和两档较高灯位。偏西灯位让石路左侧的窄亮区最接近参考，单灯时门槛偏暗，因此保留一部分宽光。
2. 在关卡中定位 Sky opening reflected in the wet stone，强度由 806 调到 535。复制其光色和投影设置，新建 Oblique daylight from the west edge of the moon gate。矩形灯位于 (2735, −110, 185) cm，朝向 (2210, 42, 0) cm，发光面 34 × 22 cm，强度 340，衰减半径 1180 cm，漫反射系数 0.89，镜面系数 0.042。更新环境反射和两处平面反射。
3. 锁定 77° 主机位复拍。左侧 x640–903、y475–549 选区的亮度第 90 百分位从约 128 升到 147，参考约 155。门槛亮度中位值从约 135 到 127，参考约 127。右侧湿石亮区仍偏弱，第 90 百分位约 129，参考约 168。
4. 用正常跟随相机实录庭院到月门后的约 11.9 m 路线。135 次向下查询均命中，球心到碰撞面约 25.0–25.8 cm。视频解码核对 135 帧。

## 补回门前东侧湿石的亮带

[目标与同机位前后对比](Evidence/RainGardenGateEastWetFlagsCompare.jpg) · [穿过月门的跟随实录](Evidence/RainGardenGateEastWetFlagsRoll.mp4)

1. 比较四组东侧灯位与参数。在主机位看右侧湿石，在东侧斜看机位和临门机位检查镜面高光。较低的灯位会照白石拱内缘，镜面系数 0.29 的一档在门前石板上形成整块高光。
2. 添加矩形灯 Low window return along the east wet flags，位置 (2780, 119, 204) cm，朝向 (2230, 91, 0) cm，发光面 46 × 30 cm，衰减半径 1080 cm，强度 420，漫反射系数 0.53，镜面系数 0.08。开启投影，灯色线性 RGB 为 (0.99, 0.95, 0.89)。保存关卡后更新环境和两处平面反射。
3. 同机位 x1030–1249、y477–547 的湿石选区，亮度第 90 百分位从约 129 升到 161，目标为 168。门槛中位值约 128，目标为 127。右侧石板下缘的大片深色水面仍比目标连贯，目标里的细碎倒影和薄水边界仍有差距。
4. 用正常跟随镜头重跑庭院至门后约 11.9 m。135 次地面查询均命中，球心到碰撞面约 25.0–25.8 cm。视频解码核对 135 帧。逐帧抽看靠近和穿门画面，球与石拱轮廓清楚。

## 让近处积水沿石板收边

[目标与同机位前后对比](Evidence/RainGardenEastWaterMarginsCompare.jpg) · [贴水实录](Evidence/RainGardenEastWaterMarginsRoll.mp4)

1. 用[积水收边脚本](../SourceArt/GateStudy/courtyard_east_water_margins.py)的 --trials 生成两档。在主机位、贴水和靠门机位比较。保留柔和档。脚本在世界 X≈16.23 m 和 17.61 m 减弱薄水遮罩，并让靠近镜头的水面逐渐收口。水面三角形覆盖面积从约 4.58 降至 4.33 m²。
2. 不带参数重建水面和对应湿边遮罩。给 Still rain on right side of gate apron 换网格，沿用原水材质和无碰撞设置。在 M_WornSlateRain 的 World-space damp stone around the actual runnel mesh 节点换遮罩，关闭 sRGB 并使用 Masks 压缩。保存后重烘环境和两处平面反射。
3. 同机位下，画面右下原先连成一片的倒影在近端收短，局部能看到石纹。中段水面 x1350–1497、y633–719 的亮度第 98 百分位从约 106 降至 99，参考约 176。收边改善了近水轮廓，中段枝影和亮天仍需要从反射捕捉本身解决。
4. 用正常跟随镜头贴水滚过约 5.9 m。69 次向下查询均命中，球心到碰撞面约 25.0–26.6 cm。按 20 帧每秒编码并解码核对 69 帧。

## 从东墙内侧补出水中竹影的亮底

[目标与同机位前后对比](Evidence/RainGardenMiddleWaterSkyCompare.jpg) · [贴水实录](Evidence/RainGardenMiddleWaterSkyRoll.mp4)

1. 把主机位中段积水的屏幕选区映射到镜像相机，由此定位东墙压顶和竹叶遮挡。在 Y=534 cm 处，中点的反射射线约通过 (2536, 534, 228) cm。比较靠墙和更远、更高的试烘位置。靠墙位置能从竹枝之间露出亮底，较远的位置仍受墙遮挡。
2. 在[浅水反射烘焙脚本](../SourceArt/GateStudy/bake_apron_view.py)的 DIFFUSE_SKY_SLOTS 增加中心 (2550, 534, 230) cm、尺寸 780 × 172 cm 的羽化面片。打开目标地图运行脚本，更新主机位和侧机位两张贴图。完成后核对临时面片已销毁。
3. 同机位中段 x1350–1497、y633–719 的亮度第 90 百分位从约 80 到 99，目标约 101。第 98 百分位从约 99 到 118，目标约 176。竹影边界在中段更容易看清，最亮的天光和近处水中的倒影仍弱于目标。
4. 贴水跟随镜头再次行进约 5.9 m。69 个地面检测和球心采样与上版逐项一致，视频解码复核 69 帧。

## 收短西侧花槽，露出端面与断石

[目标与同机位前后对比](Evidence/RainGardenWestTroughEndFaceCompare.jpg) · [贴左实录](Evidence/RainGardenWestTroughEndFaceRoll.mp4)

1. 比较只加高和缩短后加高两组试拍。只加高时，贴左镜头里仍是一道长边。选择主机位能看见花槽端面、同时保留槽脚断石的一档。
2. 在世界大纲找到 Dressed stone trough with seated coping、Short weathered stone trough 和槽内土、竹。以世界 X=1760 cm 为远端锚点，槽身沿 X 缩到 59%，沿 Z 放大到 155%。原实体碰撞应用同样的缩放。槽土及槽内竹根随 X 收短，并上移约 23 cm。断石和支撑块的高度放大到 137%，根部仍贴地。用[苔藓生成脚本](../SourceArt/GateStudy/courtyard_west_moss.py)加 --trough-length 0.59 重采样槽脚苔藓，墙脚簇留在原处。保存后重新烘焙环境和两张平面倒影。
3. 贴左正常跟随镜头滚过约 6.6 m，78 次向下检测全部命中，球心与碰撞面的距离约 25.0–25.9 cm，与改动前的采样逐项相同。横向查询确认槽前缩短后的空地可以通过，槽体和端部碎石仍命中。实录解码核对 78 帧。
4. 槽体轮廓更接近参考，石槽端面的竖缝仍偏深，断石顶面缺少参考中的颗粒与明暗起伏。

## 从扫描底色里提取断石的矿物颗粒

[目标、同机位和断石近拍](Evidence/RainGardenWestSlateMineralsCompare.jpg) · [贴左实录](Evidence/RainGardenWestSlateMineralsRoll.mp4)

1. 在主机位和槽脚近机位比较整体提亮与局部矿斑。整体提亮会冲淡断面和斜顶的明暗。选用让石底略暗、亮矿粒分散在斜面上的一档。
2. 在 M_FracturedSlate 的 Base Color Custom 节点，接入[矿斑片段](../SourceArt/GateStudy/fractured_slate_minerals.hlsl)。用扫描底色的亮度与世界坐标生成矿斑分布，远处按画面覆盖衰减细颗粒。MI_FracturedSlate 取 WestSlateMineralDetail 1.36、WestSlateNormalWeight 0.91、WestSlateRoughnessFloor 0.40。三个参数分别接入矿斑强度、扫描法线混合权重和粗糙度下限。保存后更新环境反射和两张平面倒影。
3. 1920 × 1080 同机位固定选区 x520–582、y613–652，亮度中位数由约 71 到 60，第 98 与第 10 百分位间距由约 35 到 41。近机位可见分散的亮屑。参考图的大断面更硬朗，顶面受光也更清楚。
4. 贴左跟随镜头重跑约 6.6 m。78 个地面采样与 11 次横向碰撞查询逐项与上版一致，录像解码核对 78 帧。保存后另起 UE 游戏实例复拍，断石材质正常渲染。

## 打开东墙外的天光，补回檐下层次

[目标、同机位对比与林径实拍](Evidence/RainGardenEastEaveSkyCompare.jpg) · [贴水实录](Evidence/RainGardenEastEaveSkyRoll.mp4)

1. 固定庭院主机位、东侧近机位和林中机位，比较天空本身与墙面回光。天空提亮后能读到墙外竹枝，但墙面与立柱仍暗。加入一盏宽面回光后，墙体、木柱和竹竿能分开辨认。
2. 在 [天空材质片段](../SourceArt/GateStudy/courtyard_overcast_bank.hlsl) 中，从视线的世界 Y 分量及仰角控制东侧亮云范围。MI_WoodlandSkyClouds 的 CourtyardEastSky 取 1.05。矩形灯 Soft overcast return across the east cedar posts 放在 (2080, 210, 308) cm，朝向 (2160, 538, 151) cm，发光面 470 × 225 cm，衰减半径 685 cm，强度 625，镜面系数 0.045，关闭投影。保存后更新环境反射和两张平面倒影。
3. 同机位天空选区 x1590–1729、y164–215 的亮度中位值约从 27 到 52，目标约 60。墙面选区 x1515–1679、y325–459 从约 33 到 64，目标约 68。球前石板选区 x858–1054、y559–802 由约 82 降到 73，目标约 92。东侧层次改善，整帧曝光变化使主路偏暗。
4. 贴水跟随实录约 5.9 m，69 次接触记录与改前逐项一致，录像解码核对 69 帧。另用正常时钟从出生点穿过月门，在林径输入 S，球最远到 X≈46.15 m，最后停在 X≈45.43 m。

## 补回球前石板的漫反射

[目标、同机位对比与林径实拍](Evidence/RainGardenApproachFlagsReturnCompare.jpg) · [穿月门实录](Evidence/RainGardenApproachFlagsReturnRoll.mp4)

1. 固定主机位、球前低机位和东侧机位。比较低位窄光、高位宽光及只提高曝光。只提高曝光时东墙也被抬亮。宽面光配合小幅曝光调整，能提高前景中间亮度，球底仍保留阴影。
2. 在世界大纲添加 Diffuse return above the courtyard approach flags，矩形灯位置 (1610, −95, 390) cm，朝向 (1880, 6, 3) cm，发光面 540 × 390 cm，衰减半径 820 cm，强度 850。线性 RGB (0.95, 0.98, 1.00)，漫反射系数 0.88，镜面系数 0.038，关闭投影。将 Court exposure 的 Exposure Compensation 从 −1.50 调到 −1.29 EV，更新环境反射和两张平面倒影。
3. 同机位 x858–1054、y559–802 的亮度中位值由约 73 到 91，目标约 92。东墙同一区域中位值仍约 64。前景选区 x845–1198、y760–1068 的第 90 百分位由 93 到 109，目标约 138。中间亮度接近，目标图高光更连贯，干湿对比也更明显。
4. 跟随镜头从庭院石路滚过月门约 11.9 m，135 次地面采样与此前同输入的记录逐项一致，录像解码核对 135 帧。另以正常时钟从出生点出发，在林径按 S 制动，球最远到 X≈46.17 m，最后停在 X≈45.54 m。

## 让林径石板逐步过渡到林地

[主机位、林中前后对比与碰撞剖面](Evidence/RainGardenWoodlandPathEndCompare.jpg) · [滚过最后一块石板的实录](Evidence/RainGardenWoodlandPathEndRoll.mp4)

1. 用向下射线测原石径尾部。世界 X≈52 m 处，球从石缝底床一下落到低约 32 cm 的外层地面。可见的林地由另一块网格绘制，原先未接管这里的碰撞。
2. 运行[林径建模脚本](../SourceArt/GateStudy/courtyard_woodland_walk.py)。保留约 X=49.5 m 之前的石面与床底，在末端错开三列石板的终止位置，并生成独立的土坡。土坡按 Foot of far woodland 的位置、旋转和缩放，反算原林地 GLB 的高度和 UV。UE 中更新石板和床底，给土坡与原远侧林地使用三角面碰撞。两者共用 M_WoodlandDampLoam。更新环境和两张平面反射。
3. 世界 Y=0.4 m 的测试线每 30 cm 取样。在 X=48.5–57.3 m 内，相邻采样最大高差由约 32.4 cm 降至 2.1 cm。前段石板和床底的源网格前缀逐项核对一致，三个 GLB 重建后文件指纹一致。
4. 用跟随镜头从 X≈46.96 m 滚到 X≈57.22 m。117 次向下查询全部命中，球心至碰撞面为 25.0–25.3 cm，录像解码核对 117 帧。正常时钟从出生点也能穿门滚到土面，松开制动后球会随原林地横坡偏移，尚未验证停稳。土面上的球底阴影偏浅，近看仍有悬浮感。

## 给林地上的瓷球补回接触暗部

[固定机位与跟随镜头前后对比](Evidence/RainGardenWoodlandSoilContactCompare.jpg) · [林地实录](Evidence/RainGardenWoodlandSoilContactRoll.mp4)

1. 在实际跟随镜头核对球心、向下碰撞查询和 MPC_MoonGateWater。117 帧里 BallCenterRadius 的 XYZ 追踪球心，第四分量实测为 50 cm，等于本地图瓷球的直径。材质使用其一半作为半径。
2. 从 M_WoodlandDampLoam 复制 M_WoodlandLoamContact，在 Base Color 前接入[接触遮蔽节点代码](../SourceArt/GateStudy/woodland_soil_contact.hlsl)。计算沿表面法线的净空与沿地面的距离，让暗部贴着斜坡，离地后快速衰减。MI_WoodlandLoamContact 取 WoodlandContactStrength 0.61，仅给末端土坡与远侧林地两名演员使用。更新环境与两张平面反射后复拍。
3. 固定缓坡机位的球底选区 x945–1002、y763–794，亮度中位值由约 80 到 68。在林地固定机位把球抬离接触点 16 cm 后，对同一地面选区开关该材质，亮度中位值变化小于 1。近看可辨，正常跟随镜头下暗部仍比较轻。
4. 跟随镜头复测 X≈46.96–57.22 m。117 次碰撞查询与上版逐项一致，录像解码核对 117 帧。用独立游戏实例从保存后的地图重新拍摄庭院目标机位。

## 重建林径后段的树冠和低灌木叶形

[庭院主机位、林径前后对比与叶片近拍](Evidence/RainGardenCurvedGladeCompare.jpg) · [林中跟随实录](Evidence/RainGardenCurvedGladeRoll.mp4) · [Blender 原件](../SourceArt/GateStudy/DCC/CourtyardCurvedGlade.blend)

1. 在林径中段和临近林地的两个机位分别隐藏后段树冠与低灌木、中段阔叶及其他植被。后段林地的大叶块主要来自 Glade rear canopy 和 Glade low green understory，近处个别大叶来自其他层。
2. 运行[弯叶生成脚本](../SourceArt/GateStudy/courtyard_curved_canopies.py)加 --glade。保留所有叶柄基点，重建 3,046 片后段冠叶和 1,050 片低灌木叶。叶面用五道横截面收边、弯折，UV 继续对应叶长和叶宽。两组总三角面从 21,900 增至 87,436。已复开 Blender 检查枝干、冠叶、灌木三个网格，未单独测量本轮的渲染耗时。
3. 在 UE 只替换上述两个演员的网格，使用已有含叶脉和透光控制的 M_CurvedWoodlandLeaf。保持演员变换和无碰撞设置，重烘环境和浅水反射。主机位远看变化较小，跟随镜头可以看到低灌木的边缘和叶面朝向变化。其他层仍有偏大的近叶，林中部分受光的叶片也仍偏亮。
4. 沿 X≈46.96–57.22 m 复测，117 个地面采样与改前逐项相同，视频解码核对 117 帧。另用独立 UE 实例重新截取 1920 × 1080 庭院主机位。

## 西墙补光与竹枝投影

[AI 目标与同机位前后](Evidence/RainGardenWestPlasterLightCompare.jpg) · [从庭院左侧滚过石路](Evidence/RainGardenWestPlasterLightRoll.mp4)

1. 固定主机位、低跟随机位和西墙斜侧机位。对照参考图中灰泥上的枝叶轮廓，先试从墙远端和高处向下照。几档都提高了墙面亮度，影子大多压在近处竹叶后。改从入口侧掠过已有竹丛，斜侧能看出枝干和叶片。继续把发光面放大到 26 × 22 cm 并横移后，枝影又连成大片暗部。
2. 最后在世界大纲选中 Canopy light on the west plaster。位置为 (1395, −35, 320) cm，照向 (1820, −425, 200) cm。矩形光尺寸 12 × 11 cm，衰减半径 1150 cm，强度 1610。沿用既有的光照通道 2 和实体竹子投影。重烘环境与浅水反射，再运行 CaptureRainGardenTarget.cmd。前后 Capture.json 参数完全一致。
3. 斜侧能读到枝叶轮廓，主机位依然只有靠竹丛的一小片灰泥能看出投影，近处竹叶也更亮。参考图的斑驳亮区在构图里更靠右，墙角的石砌与植被把它衬得更清楚。下一次对比应先看墙面在游戏机位露出了多少，再决定灯要怎么移。
4. 用独立游戏运行左侧原跟随镜头，输入 W 滚过约 6.59 m。78 次地面查询均命中，位置和接触采样与改前记录逐项一致。录像调取的是游戏截图，解码核对 78 帧。

## 球旁的连续湿膜

[AI 目标、同机位实拍和侧看](Evidence/RainGardenConnectedSlateFilmCompare.jpg) · [慢滚实录](Evidence/RainGardenConnectedSlateFilmRoll.mp4)

1. 固定庭院主机位、靠地低机位和东侧斜看机位。从参考图中选出球左的斜向湿面与球前细亮反光。第一版只是拓宽中间的湿膜，前景平均变亮，球左变化很小。第二版将侧向湿膜收到球旁和球后几块石面。
2. 在 M_WornSlateRain 的 Emissive Color 上游找到湿膜 Custom 节点。用[湿膜代码](../SourceArt/GateStudy/slate_patch_glints.hlsl)替换从 float slabTone 到 float branchOcclusion 之前的片段。增加一个默认值为 0 的 Scalar Parameter，名称为 SlateFilmContinuity，连入 Custom 同名输入。用世界坐标定位主湿带和左侧湿区，用石板边缘、原始湿度和反射方向衰减覆盖，沿用球底的接触遮罩。斜角远处用像素覆盖范围过滤细颗粒。右侧水面继续独立控制。
3. 在 MI_WornSlateRain 试 0、0.36、0.69、1.0，选 1.0。重烘环境与浅水平面反射后，运行 CaptureRainGardenTarget.cmd。1920 × 1080 同机位球左选区 x665–872、y574–713 的亮度第 90 百分位从约 84 到 109，目标约 120。球前选区的第 90 百分位从约 109 到 116，目标约 138。石缝和接触暗部可辨，球前最亮的高光也被压低，目标图更窄、更亮的连续反光仍有差距。
4. 独立游戏用原跟随镜头，交替输入 W 和 S 慢滚约 1.42 m。60 次向下查询均命中，位置和接触记录与同路线基线逐项一致。录像来自连续的游戏截图，解码复核为 60 帧。

## 右侧浅水倒影里的枝间亮光

[目标图、同机位前后与贴水对照](Evidence/RainGardenPuddleApertureCompare.jpg) · [贴水跟随实录](Evidence/RainGardenPuddleApertureRoll.mp4)

1. 固定庭院主机位与贴水机位。将 PlanarReflectionWeight、ApronCapturedSkylight 和 ApronBambooContrast 一起设为 0 时，竹竿倒影减弱。另试关闭原立方体与模拟天光补光，平面捕捉里的枝叶仍清楚，但枝叶背后偏暗。对镜像射线试烘两处靠近入口的羽化亮面，两档都压低了中段最亮的部分，因此沿用正式捕捉。
2. 在 M_ApronReflectionView 平面倒影 Custom 节点中，从 float skyBetweenStems 到 return reflectedCourt 之前换入[枝间亮光代码](../SourceArt/GateStudy/apron_reflection_bamboo_contrast.hlsl)。加标量输入 ApronPuddleAperture，默认 0。高亮由清晰捕捉的绝对亮度及其相对模糊捕捉的亮度比共同筛选。再乘以水深、平面捕捉覆盖和沿世界 X 渐入渐出的权重，限制在近处几段浅水。
3. 在 MI_ApronReflectionView 对照 0、2.4、5.0 和 9.0，取 9.0。1920 × 1080 的同机位实拍里，近水 x1480–1664、y825–984 的亮度第 98 百分位从约 87 升到 99，目标约 162。中段 x1350–1497、y633–719 从约 118 到 133，目标约 176。中段已有更清楚的亮底，近水仍偏灰，水面断续轮廓和目标也有差异。
4. 用独立游戏的正常跟随镜头贴水滚过约 5.84 m。69 次地面查询均命中，位置与接触记录和同路线基线逐项一致。录像解码核对 69 帧。

## 把近水的小洼分开并移向东侧

[AI 目标、同机位实拍和网格试拍](Evidence/RainGardenEastPuddleBedsCompare.jpg) · [贴水行进](Evidence/RainGardenEastPuddleBedsRoll.mp4)

1. 在同一主机位把参考水面上的像素反投影至石路平面。参考中 x1530、y766 对应世界 X≈16.60 m、Y≈2.29 m。参考的近处湿区主要在 Y≈2.3–2.5 m，旧网格在 X<20.5 m 的水平面积加权中心约为 Y=1.96 m。
2. 运行[石板浅洼脚本](../SourceArt/GateStudy/courtyard_east_puddle_beds.py)。脚本在原石板和灰缝上同步压出五处局部浅洼，再按实际高度栅格生成水面和濡湿边缘。石板与灰缝的拓扑一致，Y≤1.89 m 顶点位置逐项一致，最深处下压约 2 cm。在主机位、侧机位和门槛机位对比正常宽度和较窄档，选正常宽度。水面三角形的水平面积由 4.33 m² 减到 3.29 m²，近处加权中心移到 Y≈2.30 m。
3. 用导出的三个 GLB 替换原庭院可见石板、灰缝和独立水面，沿用各自材质及禁用碰撞设置。在 M_WornSlateRain 中选择 World-space damp stone around the actual runnel mesh，换为同批生成的遮罩并关闭 sRGB，压缩设为 Masks。重烘环境及两张平面倒影。主机位的几段水迹沿右侧分开，球前腾出了更完整的石面。贴水斜看有些水边仍过于圆滑，前景最亮的倒影也比参考弱。
4. 以同一套 Capture.json 参数复拍。独立游戏用原跟随镜头贴水滚过约 5.84 m，69 次地面查询全部命中，位置和接触记录与改前逐项一致。实录解码核对 69 帧。

## 平衡月门与门后石路的光线

[目标与同机位实拍](Evidence/RainGardenWoodlandThresholdLightCompare.jpg) · [过门后跟随实录](Evidence/RainGardenWoodlandThresholdLightRoll.mp4)

1. 固定庭院、门槛和林径三机位。先轮流隐藏靠门竹丛和连续竹林，再试降低叶片漫反射及透光。局部叶片变暗，门槛与门后石路的明暗落差仍在。逐灯开关确认 Second canopy opening over the moon gate sill 是门槛亮区的重要来源。全关会让进门的第一段石路一起变暗。
2. 将这盏灯从 1285.2 调到约 951。新增 Diffuse sky below the gate-side canopy，位置 (3560, 0, 446) cm，照向 (3490, 0, 5) cm，矩形光源 455 × 245 cm，衰减半径 760 cm，强度 550，镜面系数 0.037，线性 RGB (0.96, 0.98, 1.00)，关闭投影。和更近、更弱的方案对比后，保留此档。保存地图，更新环境与两张水面反射。
3. 在 1920 × 1080 庭院主机位，门后石路选区 x932–990、y389–424 的亮度中位值约从 78 到 91，参考约 96。门槛附近从约 125 到 113，参考约 123。过门方向更连贯，深处石路和天光仍比参考暗，近竹叶也仍偏亮。
4. 固定步长跟随镜头实测约 5.11 m，62 次地面查询全部命中。相对该路线的历史记录，球心最大纵向差约 0.62 cm。实录解码核对 62 帧。另以正常游戏时钟从出生点穿过月门，最远到 X≈50.35 m，林径 48 次地面查询均命中。

## 球前石板改为横向长板

[AI 目标、同机位实拍和侧机位](Evidence/RainGardenCrosslaidFlagsCompare.jpg) · [原跟随镜头慢滚](Evidence/RainGardenCrosslaidFlagsSlowRoll.mp4)

1. 对照参考图里球前连续的横缝，检查主机位、贴水侧机位和门槛机位。用[横铺石板生成脚本](../SourceArt/GateStudy/courtyard_crosslaid_flags.py)的 --trial 对比两档进深。在球旁保持原扫纹的尺度和横向配料，改石板的前后进深，向门槛渐变。正式档前景进深系数最低为 0.77。世界 X=14.5–19.7 m、中心偏移小于 2.65 m 的石板，进深中位数约由 0.85 m 降到 0.63 m，横宽约由 1.15 m 到 1.17 m。
2. 以重铺后的石面计算右侧水网格及湿边遮罩。保留原五处浅洼的轮廓与高度规则。水网格水平面积约由 3.29 m² 到 3.30 m²，近段加权中心仍约为 Y=2.30 m。用同一常量地面输入调用新旧铺石函数，省略新增的进深参数，核对近景测试段的顶点、三角面、UV 和顶点色逐项一致。
3. 在目标关卡替换 Worn slate flags from entry to moon gate 和 Still rain on right side of gate apron 的网格，保留两者材质和无碰撞设置。将新遮罩接到 M_WornSlateRain 的 World-space damp stone around the actual runnel mesh，关闭 sRGB，压缩设为 Masks。更新环境和两张平面反射。主机位横缝更连贯，球前的石材微颗粒和碎亮高光仍比参考粗。
4. 使用同一套 Capture.json 参数复拍。庭院中线用 W 和 S 慢滚 3.84 m，160 次地面查询均命中，实录解码核对 160 帧。贴水路线另复测 69 个采样，位置和接触记录与改前逐项一致。

## 收细瓷球前的湿石反光

[目标图、同机位实拍和低机位细节](Evidence/RainGardenSlateFineSheenCompare.jpg) · [跟随镜头慢滚](Evidence/RainGardenSlateFineSheenRoll.mp4)

1. 在主机位、低机位与东侧机位，把湿膜试拍强度设为 0、0.36、0.69 和 1.0。第一轮较宽的反光让紧邻相机的板面亮度偏高。第二轮收窄湿光带，在世界 X=14.50–15.55 m 按距离渐入，再让它沿原有湿膜范围退去。两轮都保留原来的接触暗部。
2. 在 M_WornSlateRain 的 Emissive 上游，找到从 float slabTone 到 float branchOcclusion 之间的 Custom 代码，换入[湿石片段](../SourceArt/GateStudy/slate_patch_glints.hlsl)。把默认值为 0 的标量参数 SlateFineSheen 接入同名输入。用约厘米级的世界坐标细颗粒调制反光，按像素覆盖衰减细节，结合现有湿度、板缝遮罩与观察角度。MI_WornSlateRain 选 0.69。更新环境和两处浅水反射。
3. 同机位 x845–1198、y760–1068 球前选区的亮度第 90 百分位从约 121 到 134，AI 目标约 138。球左选区在取整后数值一致。球前反光比上版连贯，典型中间亮度仍比目标高，最亮的反光又低于目标。目标图的亮暗反差还需要从石材底色、粗糙度和反射一并调整。
4. 用独立游戏的原跟随镜头在中线慢滚 3.84 m。160 个地面查询全部命中，球心位置和接触记录与横铺石板版逐项一致。录像解码核对 160 帧。

## 联调球前石板底色与湿膜

[目标与 UE 同机位对比](Evidence/RainGardenSlateForegroundAlbedoCompare.jpg) · [慢滚实录](Evidence/RainGardenSlateForegroundAlbedoRoll.mp4)

1. 固定主机位、贴地低机位和东侧机位。底色单独压低时，球前最亮区域也变弱。第二轮保留原 Wet、石缝和球底遮罩，分开比较底色与湿膜强度的三组组合。
2. 在 M_WornSlateRain 的原 Base Color 输出后加入 [SlateForegroundDensity 节点](../SourceArt/GateStudy/slate_foreground_albedo.hlsl)，接入其原颜色、世界位置以及默认值为 0 的同名标量。压暗在世界 X=16.40–18.35 m 渐退。更新[原湿膜片段](../SourceArt/GateStudy/slate_patch_glints.hlsl)，把 SlateFineSheen 的反光强度范围扩到 2，原碎高光的衰减仍限制在 0–1。实例取 SlateForegroundDensity 1.0 和 SlateFineSheen 1.55。更新环境与两处平面倒影。
3. 1920 × 1080 同机位 x845–1198、y760–1068 的选区，中位亮度从约 106 到 93，参考约 88。第 90 百分位从约 134 到 140，参考约 138。第 98 百分位约 162，参考约 184。亮暗分开后，石板起伏和接触暗部更好辨认。最亮的反光仍偏弱，画面右侧水面的形状和倒影仍有差距。
4. 原跟随镜头中线慢滚约 3.85 m，160 次地面查询全部命中，球心到碰撞面为约 25.0–25.8 cm。与上版同输入脚本相比，采样最大横向差约 7.13 cm，纵向差约 1.81 cm。视频解码核对 160 帧。

## 整场复核左侧石槽与门后树层

[目标图、同机位前后和整条路线的三个节点](Evidence/RainGardenFramingCompare.jpg)

1. 左侧石槽用了三机位试过的退后档。石槽和断石一起沿世界 X 向月门移 38 cm、向西移 9 cm。槽身和碰撞高度乘 0.84，石片和其对应碰撞高度乘 1.20，土和槽内植物随槽沿降低。运行[苔藓脚本](../SourceArt/GateStudy/courtyard_west_moss.py)，参数为 --trough-length 0.59 --trough-shift 0.38 -0.09 --paving SourceArt/GateStudy/CourtyardCrosslaidFlags.glb。槽脚苔藓按新地面落位，墙边苔藓使用原分布。
2. 用[林缘模型脚本](../SourceArt/GateStudy/courtyard_woodland_window_trees.py)的 --framed 生成两侧树干和树冠。保留十棵树的前后布置，靠门几棵加粗，主枝总数从 100 降到 70。一起替换原 Window broadleaf trunks 和 Window broadleaf canopy，两者沿用原材质与无碰撞设置。整场一次更新环境反射和两份水面捕捉。
3. 前后 Capture.json 一致。主机位左侧能看到更多墙脚，门后的前后树层更易区分。目标图里较亮的远处天光、石槽材质以及几处清晰的水面反光仍有差距。贴左路线约 6.59 m，78 次地面查询全部命中，横向射线在新位置能命中槽体与断石。
4. 独立游戏以原跟随相机从出生点穿过月门，最远到世界 X≈51.80 m。251 次地面查询全部命中，实录以 960 × 540 采集并解码核对 251 帧。Windows 包另行启动，确认直接加载庭院地图。

## 联调林径背光和右侧浅水倒影

[目标、同机位 UE 与过门实拍](Evidence/RainGardenDaylightCompare.jpg)

1. 在庭院、贴水处和林径固定机位，比较林径补光、雾自发光和浅水反射的几档组合。仅提高枝间亮光时，近处水洼轮廓变化很小。选用提高平面镜像增益、减少亮部压缩的一档，保留浅水原有网格和深度遮罩。
2. 在原关卡把 Glade rear skylight 调到 1985.6，Soft sky return along the middle woodland walk 调到 1207。Distant woodland air 的 Fog Emissive 线性 RGB 调为 (1.6125, 1.7544, 1.8834)。MI_ApronReflectionView 对应 ApronPuddleAperture 20、PlanarReflectionGain 26.112 和 ApronHighlightCompression 0.082。保存后统一更新庭院、浅水环境捕捉及两份平面倒影。
3. 同机位深林选区 x918–1009、y290–364 的亮度中位值约从 96 到 110，目标约 116。中段水面 x1350–1497、y633–719 的亮度第 98 百分位从约 128 到 143，目标约 176。远处枝叶与雾层能分开，中段枝影下的亮底更清楚。近水的高反差仍不足，门后天光最高处也还弱于目标。
4. 独立游戏从庭院出生点越过月门到世界 X≈51.80 m，251 次地面查询全部命中，连续游戏实录解码核对 251 帧。Windows 试玩包独立启动后直接加载 L_RainGardenTarget。

## 收淡墙面上部的斑驳

[目标、同机位实拍与整段路线](Evidence/RainGardenWallFinishCompare.jpg)

1. 在庭院主机位、左墙斜角和门槛各拍三档。分别比较原来的 0.18 / 0.17、0.38 / 0.45、0.54 / 0.62。第三档让大块斑驳不再集中在门洞两侧，靠近时仍能看见灰泥细纹、墙脚潮痕和外露砌体。
2. 给世界大纲中的 `Plaster face with broken edge` 和 `Lime-plastered gate spandrel` 分别指定 `MI_WestCourtyardLime` 和 `MI_GateCourtyardLime`。在材质实例中勾选 `LimeToneBlend`，设为 0.54 和 0.62。父材质按世界高度在 Z=38–167 cm 逐步混入中性灰泥。潮痕、苔藓和原扫描法线沿用原接线。保存后统一更新环境和两张平面反射。
3. 两次主机位的 `Capture.json` 一致。门左选区 x680–774、y240–398 的亮度第 10 到第 90 百分位跨度从约 35 降到 25，目标图约 21。这个变化对应墙面整体色差收小。右侧浅水的亮边和门后远树的剪影仍是整帧里较明显的差距。
4. 以独立游戏的跟随镜头从出生点越过月门，最远到世界 X≈51.80 m。251 次地面查询全部命中，球心位置和地面距离与上一版逐项一致。实录解码核对 251 帧。Windows 包另行启动，直接加载 `L_RainGardenTarget`。

## 让右侧浅水的枝影更清楚

[AI 目标、UE 同机位与试玩对照](Evidence/RainGardenWaterCoreCompare.jpg)

1. 在庭院主机位、贴水低机位和横移机位分别试三组水材质参数。保留原版捕捉图、池底和湿边。先看同一枝影的亮底与暗枝是否都能辨认，再看相机横移时相邻的浅洼是否仍能分开。
2. 打开 `MI_ApronReflectionView`。把 `RunoffEdgeCoverage` 调到 1.18，`ApronSurfaceBreakup` 调到 0.26，`ApronCapturedSkylight` 调到 12.045，`ApronFilmEdgeLight` 调到 2.494，`ApronPlanarMip` 调到 0。材质以水深限制反射覆盖，减弱池心的噪声切分，并让亮天与薄水边缘各自使用原有权重。场景模型和光源没有变动，沿用现有反射捕捉。
3. 同机位的中段水洼选区 x1350–1498、y633–720，亮度第 98 百分位约从 144 到 156，目标约 176。该区域的中位亮度约从 83 到 81。三机位里能同时辨认较亮的天空反射与被它衬出的枝叶。右下最近的水面选区，第 98 百分位仍约 89，目标约 136。中段和最近的反差仍有不同，需要按反射来源分别判断。
4. 用原跟随镜头以 W 和 S 慢滚 3.50 m，160 次地面查询全部命中，球心到地面的距离为 25.0–25.8 cm，录像解码核对 160 帧。另从出生点越过月门至世界 X≈51.80 m，251 次地面查询的位置和距离与上一版逐项一致。Windows 包直接加载庭院地图。

## 拉开月门内的竹林与远树层次

[AI 目标、UE 同机位和门内外连续路线](Evidence/RainGardenWoodlandLayersCompare.jpg)

1. 锁定庭院、门槛、林径三个视角。逐组比较门边竹和后段枝冠的横向间距。门洞左缘的亮斜竹移开后，能透出背后的直立树干。门槛处也能看见更多石路与林地的交界。
2. 在世界大纲同时调整 `Gate bamboo culms`、`Gate bamboo leaf sprays`、`Gate light bamboo twigs`、`Gate light sparse leaf sprays`。以 Y=0 为基线，将四个演员的 Y 缩放各乘 1.42。成对改枝干和叶片以保留贴合。`Glade forked trunks`、`Glade rear canopy` 和 `Glade low green understory` 的 Y 缩放各乘 1.16。七个演员原点都在 Y=0，无需平移。
3. 运行[竹影烘焙脚本](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)的 `--gate-width-scale 1.42`，重导入 `T_CourtyardGateLeafShadow`，关闭 sRGB，使用 Masks 压缩和 Clamp 寻址。随后更新场景立方体捕捉和两张浅水镜像，让地面影子与倒影对应新竹位。
4. 同机位的门洞左缘选区 x842–904、y260–363 中，第 98 百分位亮度由约 208 降到 179，目标约 175。门洞中央远树中位亮度维持约 110，目标约 116。局部亮叶减少，目标里的连续天光和远处逐层变淡的树干仍有差距。
5. 首次终审截图发现球在拍摄前移位，旧记录仍写入预设坐标。拍摄工具现固定独立审片进程里的球，截图时校验实测坐标，复拍后再做对照。普通试玩从出生点越过月门到世界 X≈51.80 m，251 个球心和地面检测样本与上一版逐项一致。实录解码核对 251 帧，Windows 包独立启动后直接加载庭院地图。

## 让近景湿石保留扫描的细颗粒

[目标、同机位前后和贴地试拍](Evidence/RainGardenMineralSlateCompare.jpg)

1. 在相同机位放大球前石面。旧版高光由较大的斑块组成，细颗粒主要出现在暗处。测试了两组扫描纹理强度与取样尺度。第一组放大图里亮部细节反而减少。第二组把扫描在世界坐标中的平铺边长从 75 cm 增至 115 cm，并加强扫描坡度在湿亮区域的作用，再检查贴地镜头和东侧斜看。
2. 运行[纹理生成脚本](../SourceArt/GateStudy/slate_mineral_relief_texture.py)，复用 Rock 01 的 `StoneGrain.jpg` 和 `StoneAlbedo.jpg`。生成的 `CourtyardSlateMineralRelief.png` 用 R、G 保存重置中值后的法线侧向分量，B 保存去掉大尺度亮度后的细纹。导入时关闭 sRGB，使用 BC7。原始扫描和几何仍可独立调整。
3. 在 `M_WornSlateRain` 的底色、法线和[湿膜高光](../SourceArt/GateStudy/slate_patch_glints.hlsl)三处接入同一张扫描细节。用[法线片段](../SourceArt/GateStudy/slate_mineral_normal.hlsl)与[底色片段](../SourceArt/GateStudy/slate_mineral_color.hlsl)将同一颗粒对齐。`MI_WornSlateRain` 的 `SlateMineralRelief` 取 1.0，`SlateFineSheen` 取 1.612，细节在世界 X=18.00–22.80 m 逐渐退出。统一更新立方体捕捉和浅水镜像。
4. 同机位在球前 x845–1198、y760–1068 选区，以水平方向亮度二阶差分的平均绝对值记录细一级的明暗变化，UE 从 4.0 到 5.8，目标图约 11.0。最高一档湿光仍低于目标，左侧暗石的中位亮度也从约 64 到 63，目标约 74。局部表面更有颗粒，铺地明暗分布仍有差距。
5. 以原跟随镜头慢滚 3.50 m，160 次地面查询全部命中，球心离地 25.0–25.8 cm。出生点至林径的 251 个球心位置和地面样本与上一版逐项一致。分别解码核对 160 帧、251 帧。Windows 包独立启动后直接进庭院。

## 分开调整左侧暗石回光与林径天光

[AI 目标、同机位前后及贴地视角](Evidence/RainGardenWestReturnCompare.jpg)

1. 用 1920 × 1080 主机位，将画面上球左侧暗石选区投回地面。以 Z≈2 cm 为基准，选区约落在世界 X=14.7–15.5 m、Y=−1.17 至 −0.41 m。分别拍基准、只加地面回光、两档近远联调。结合贴地机位对照中央湿光，林中机位检查后段树干和石路的分离度。
2. 在 `Target frame/10 Light through the moon gate/Paving return` 的 `Soft wash from the west gallery onto the entry paving`，使用位置 (1565, −194, 137) cm、目标点 (1450, −82, 4) cm、发光面 186 × 97 cm、衰减半径 320 cm、强度 166、线性 RGB (0.94, 0.97, 1.00)。仅启用光照通道 1，镜面系数设为 0，关闭投影。用石板已启用的通道 1 保留低处回光范围。
3. 将 `Glade rear skylight` 强度设为约 2243.73，`Distant woodland air` 的 Fog Emissive 设为线性 RGB (1.7899, 1.9474, 2.0906)。`MI_WoodlandSkyClouds` 的 `CourtyardCloudValue` 取 1.824。统一更新环境立方体和两张浅水镜像。
4. 主机位球左侧 x585–792、y889–1044 的中位亮度约从 63 到 76，目标约 74。中央湿石亮度第 98 百分位约从 167 到 168，目标约 185。门后林缘中位亮度约从 110 到 114，目标约 116。月洞门上半部的天空与高枝选区中位亮度约为 145，目标约 167，天空形状与高亮的差距仍可辨。
5. 用正常跟随镜头慢滚 3.50 m，160 次地面检测全部命中，球心距地 25.0–25.8 cm。从出生点过月门到林径，251 个球心位置和地面样本与上一版逐项一致。两段录像分别解码核对 160 帧、251 帧。Windows 包独立启动后直接进入庭院。

## 错开球前几排石板的纵缝

[AI 目标、同机位前后和贴水视角](Evidence/RainGardenStaggeredFlagsCompare.jpg)

1. 主机位往球前看，几排石板的纵缝原先几乎沿湿光连成一线。对照目标后建立两档横向错缝，在庭院、贴水侧和门槛视角下检查接缝与水边。选位移较明显的一档，保留原横铺的行距和地形采样。
2. 运行[横铺生成脚本](../SourceArt/GateStudy/courtyard_crosslaid_flags.py)的 `--staggered`，生成石板、水面和湿度遮罩。每排利用上一排的缝位调整当前纵缝，优先把相距不足约 27 cm 的缝错开。受影响区域在石路横向两侧及接近月门前逐步退出。选定版的近段石板横宽中位数约 1.18 m，最窄约 0.45 m，网格顶点和三角面数量与原版相同。
3. 在 UE 替换 `Worn slate flags from entry to moon gate` 和 `Still rain on right side of gate apron` 的网格。给 `M_WornSlateRain` 的 `World-space damp stone around the actual runnel mesh` 输入新遮罩，关闭 sRGB 并使用 Masks 压缩。重新按石面高度裁出的水面约为 3.302 m²，改前约 3.300 m²。沿用石板和水面的材质与无碰撞设置，更新立方体捕捉和两张浅水镜像。
4. 关闭错缝参数后重建的基准 GLB 与原版哈希一致。启用后，主机位球前的纵缝在不同石板行错开，视线沿横缝移过去时更接近目标。参考里的板口更破碎，湿石亮斑也更不均匀，留待后续核对。
5. 原跟随镜头慢滚 3.50 m，160 次地面检测全部命中。普通试玩从庭院经月门到林径，251 个球心位置和地面样本与上一版逐项一致。两段录像分别解码核对 160 帧、251 帧。Windows 包独立启动后直接进入庭院。

## 用岸线距离把浅水接到湿石上

[AI 目标、同机位前后及贴水视角](Evidence/RainGardenShoreTransmissionCompare.jpg)

1. 对照右下的灰蓝水边和中段天光倒影。只用水深削弱浅边后，亮边仍成带。部分边缘顶点会同时拥有较高的水深值，因此加入与水深分开的岸线距离。在 `CourtyardStaggeredFlagsWater.glb` 的三角网中找只属于一个面的边，收集其顶点，再计算每个水面顶点在平面内到最近岸边顶点的距离。
2. 运行[岸线距离生成脚本](../SourceArt/GateStudy/courtyard_apron_shore_distance.py)。在新网格 R 通道中将岸边记为 0，距岸边 22 cm 及以上记为 1。前后 7484 个顶点的位置、13646 个三角面、UV 和 GBA 通道逐项一致，A 仍代表水深。将生成的 `CourtyardShoreDistanceWater.glb` 指定给 `Still rain on right side of gate apron`，保持无碰撞。
3. 在 `M_ApronReflectionView` 接入[透明度片段](../SourceArt/GateStudy/apron_shore_transmission.hlsl)与[底色片段](../SourceArt/GateStudy/apron_shore_color.hlsl)。透明度按岸线距离和水深过渡，岸边用石板同一张扫描图的细纹打散。随后在[反射片段](../SourceArt/GateStudy/apron_reflection_bamboo_contrast.hlsl)压低最浅处的冷色边光。现有反射捕捉继续使用。
4. 比较 `ApronShoreTransmission` 的 0、0.62 和 1.0 三档，正式实例使用 1.0。贴水和横移时，反光池心与干石间多了一层可辨的过渡，最亮的中段倒影基本保留。右下长水洼仍偏蓝灰，倒影形状和亮度与目标有差距。
5. 主机位中段水洼选区 x1350–1498、y633–720 的亮度第 98 百分位仍约 153，第 90 百分位从约 132 到 127。水洼的最亮部分保留，中亮过渡收淡。目标图在同区的第 98 百分位约 176，右下水洼的亮度差更大。
6. 用 W 和 S 沿右侧浅水慢滚约 3.81 m，160 次地面检测全部命中，球心距地 25.0–26.3 cm。出生点到林径的 251 个位置和接触采样与上版逐项一致。两段录像分别解码核对 160 帧、251 帧。Windows 包独立启动后直接进入庭院。

## 联动验证门外天光、林径和右岸

[AI 目标、重烘焙前后与多视角试拍](Evidence/RainGardenLinkedLightCompare.jpg)

1. 在庭院主机位、右岸横移机位和门槛各拍三组。保留原版作基线，第二组只提高门外天光，第三组再加入浅水和墙脚调整。只提天光时林径更明亮，中段水面高亮读数基本相同，说明只改灯强度不足以改变当前水面的反射表现。
2. 选定联动版。在 `Glade rear skylight` 将强度乘 1.25，得到约 2804.66。将 `Distant woodland air` 的 Fog Emissive RGB 乘 1.10，得到约 (1.969, 2.142, 2.300)。在 `MI_WoodlandSkyClouds` 将 `CourtyardCloudValue` 设为 2.33472。门槛机位还能看见两侧前层竹干和远处林径。
3. 在 `MI_ApronReflectionView` 将 `ApronPuddleAperture`、`PlanarReflectionGain`、`ApronHighlightCompression` 和 `ApronFilmEdgeLight` 分别设为 29、32、0.055、1.60。侧看时，隐藏三块 `Weathered bank stone` 后柱脚与矮墙的连接更清楚。它们的中心约位于 X=17.69、18.52、21.78 m，Y=5.71、5.95、6.13 m。三块原有碰撞均已关闭。保留演员，关闭游戏中显示。保存后更新环境立方体、浅水立方体及两张平面反射。
4. 前后固定机位的 `Capture.json` 一致。按 1920 × 1080 对齐，同机位中段水洼选区的第 98 百分位亮度约从 153 到 165，目标约 178。最近右侧选区约从 85 到 96，目标约 125。门洞上部第 98 百分位约从 196 到 197，目标约 237。林径中央的亮度中位值已由约 113 升到 121，目标约 115。下一步要缩小林中亮底的面积，靠树干和局部透光拉出层次，同时让近水反射的形状更贴近目标。
5. 新版 Windows 包打包成功，独立启动直接加载庭院地图。全程 251 个采样和右侧慢滚 160 个采样均与上一版逐项一致，实录分别解码核对 251 帧、160 帧。跟随镜头下能读出球和门洞；右岸仍有几块零散亮石，跟长水洼一起形成较多前景亮点。[试玩包](../Saved/GardenBuild/RainGardenLinkedLightReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenLinkedLightReview/RainGardenLinkedLightRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenLinkedLightReview/RainGardenLinkedLightSlow.mp4)

## 抬高月门后两岸的树冠起点

[AI 目标、UE 同机位前后和门洞放大](Evidence/RainGardenRaisedBankCompare.jpg)

1. 先把门洞局部放大。目标图两侧最先读到的是直立树干，随后是高处叶冠、天光和地面投影。当前门洞中段有多层细枝横过，叶片和均匀灰雾连在一起。先试不同雾密度与补光，再分组临时隐藏竹叶和远层树冠，辨认各组网格对画面的贡献。仅压雾仍会看到横枝；整组隐藏远叶会露出过多空枝。
2. 用[林缘脚本](../SourceArt/GateStudy/courtyard_woodland_window_trees.py)的 `--raised` 重建树干和叶冠。沿用两岸十棵树的根部、树高和主枝数量。靠近石路的每棵树从原先约 35% 树高处分枝，调整为世界 Y 负侧约 47%、正侧约 55%。根据树干取样，从相同的枝端同步生成叶片。用生成的 `CourtyardRaisedBankTrunks.glb` 和 `CourtyardRaisedBankCanopies.glb` 替换 `Window broadleaf trunks` 与 `Window broadleaf canopy` 的网格，沿用原材质、变换和无碰撞设置。
3. 选用保留薄雾的一档。在 `Distant woodland air` 将自发光 RGB 乘 0.84，径向及高度消光分别乘 0.92 和 0.95。`Soft sky return along the middle woodland walk` 强度用 989.74，`Diffuse skylight above the woodland clearing` 用 1483.3。检查庭院、门槛和林中三个视角，再更新环境反射、浅水反射和两份平面捕捉。
4. 两次同机位拍摄参数一致。门中段同一选区的亮度中位值约从 121 到 113，目标约 115。右侧树干的可见长度增加。门洞上部和门下石路的高亮仍低于目标，其中门下选区的第 98 百分位亮度约 147，目标约 225。跟随镜头能看到门前枝影，固定机位里的投影长度和明暗分布仍有差距。门洞中间低处的远叶仍偏密。
5. 原 `--framed` 模式的两份网格重建后与上版一致。新 Windows 包启动后直接加载庭院地图。正常跟随视角下复核门前、门槛和林中。全程与慢滚的接触采样分别为 251 和 160 次，两组数据均与上版逐项一致，视频已按对应帧数解码核对。[试玩包](../Saved/GardenBuild/RainGardenRaisedBankReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenRaisedBankReview/RainGardenRaisedBankRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenRaisedBankReview/RainGardenRaisedBankSlow.mp4)

## 把门外来光带到月门门槛

[AI 目标、UE 同机位前后与门槛放大](Evidence/RainGardenSillLightCompare.jpg)

1. 在庭院、门前和门内分别比较原位增亮、东侧来光及西侧来光。原位增亮主要让门内一小段石路变亮。西侧窄光口让门槛亮面与庭院的湿石高光更连贯。强光初试在竹林里出现明显的体积亮团。关掉该灯的体积散射后，保留地面光斑和球影。
2. 在 `Second canopy opening over the moon gate sill` 设置位置 (3020, −124, 248) cm，朝向 (2405, 37, 2) cm。发光面 36 × 24 cm，强度 5400，镜面系数 0.013。保留投影，体积散射强度设为 0。在[竹影烘焙脚本](../SourceArt/GateStudy/courtyard_gate_leaf_shadow.py)同步第二光源位置、朝向和光口尺寸，按 `--gate-width-scale 1.42` 重建贴图。前后像素比较确认 R、B 通道逐像素一致，G 通道更新。导入 `T_CourtyardGateLeafShadow` 时关闭 sRGB，使用 Masks 压缩和 Clamp 寻址，再更新环境及两处平面反射。
3. 同机位的门槛选区 x916–1001、y423–482，第 98 百分位亮度约从 147 到 220，目标约 225。该区中位亮度约从 105 到 162，目标约 143。门外一段的最高亮度也增加，亮面分布仍比目标平，内侧光带后缘从移动视角看仍较硬。对照图里更接近目标的是亮度上限，横跨门前的长枝影和碎亮面仍有差距。
4. 新版 Windows 包独立启动进入庭院。正常跟随镜头检查了门前、球经过门槛和进入林内。瓷球暗轮廓与门槛亮面可分辨。全程 251 次和右侧慢滚 160 次接触采样均与上版逐项一致。两段视频按对应帧数解码核对。[试玩包](../Saved/GardenBuild/RainGardenSillLightReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenSillLightReview/RainGardenSillLightRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenSillLightReview/RainGardenSillLightSlow.mp4)

## 减弱穿门后石路的横向亮暗分界

[目标、同机位 UE 前后及门内试验对照](Evidence/RainGardenSillFalloffCompare.jpg)

1. 在庭院、对准门槛及穿门后三个视角比较。矩形灯单独照明时，石路走到固定距离后突然暗下来。用聚光灯的内、外锥角控制光束边缘，先单灯试范围，然后用低强度矩形灯补回门下亮面。单用聚光时门槛太暗，三档混合中选用灯位较深、投向门外的一档。
2. 将 `Second canopy opening over the moon gate sill` 矩形灯降到 1836（原强度的 34%）。沿用它的灯位和现有石面竹影遮罩。启用关卡已有的 `Soft daylight through moon gate` 聚光灯，放在 (3150, −98, 292) cm，朝向 (2185, 24, 0) cm。强度 7600 cd，内外锥角 18° 和 50°，衰减半径 1720 cm，光源半径 15 cm，软光源半径 8 cm，漫反射 0.89、镜面 0.026。启用光照通道 0 和 1，开启实体投影，体积散射为 0。重新捕捉环境及浅水反射。
3. 门内机位的石路右侧选区中，y745–754 到 y780–789 的亮度中位值变化从约 110 减到约 67，横向亮边仍可见，跨越时变化较缓。重烘焙后，固定审片在门槛选区的第 98 百分位亮度约从 220 回落到 197，目标约 225。门外湿石选区仍约为 192。参考里断续的长影形状仍有差距。
4. Windows 包已独立启动验证，正常跟随镜头检查了球穿门后经过亮带、进入远林的过程。全程 251 个样本和慢滚 160 个样本与上版一致，两段视频已解码核对。[试玩包](../Saved/GardenBuild/RainGardenSillFalloffReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenSillFalloffReview/RainGardenSillFalloffRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenSillFalloffReview/RainGardenSillFalloffSlow.mp4)

## 让花槽后方的灰泥断面和砌体可读

[AI 目标、UE 前后与左墙放大](Evidence/RainGardenExposedWestWallCompare.jpg)

1. 固定主机位放大左墙，再看贴墙视角。原露石的峰值落在花槽竹叶后。参考里花槽末端能看到一片向墙角下降的外露砌体。以原墙的坐标为基准，把剥落口最高点从约 1.23 m 抬到约 1.68 m，峰值沿墙向月门侧移动约 1.6 m。向下收出不等高的断面，让底部露石接到墙脚的土和植被。
2. 运行[左庭建模脚本](../SourceArt/GateStudy/courtyard_left_forecourt.py)的 `--exposed-wall`。分别导入 `CourtyardExposedWestPlaster.glb`、`CourtyardExposedWestFieldstones.glb`、`CourtyardExposedWestMortar.glb`，赋给 `Plaster face with broken edge`、`Exposed fieldstone courses`、`Recessed mortar behind stone`。三个网格共用原基点，各自沿用灰泥、石材和灰浆材质与无碰撞设置。原墙体继续承担碰撞。新旧两组网格重建后均与各自基准文件逐项一致。
3. 在侧看时保留竹影并照清石缝。将 `Canopy light on the west plaster` 放到 (1485, −68, 317) cm，照向 (2010, −424, 129) cm，发光面 22 × 15 cm，强度 2050。使用原光照通道，重新捕捉环境和水面反射。主机位前后拍照参数一致，贴墙机位能分清灰泥薄边和内层砌体。参考中的小块石形更不规则，花槽粗糙度和边缘薄苔仍有差距。
4. 新 Windows 包独立启动进入庭院。贴左约 6.58 m，78 次地面检测命中，11 次横向检测的命中对象与之前逐项一致，仍能分别测到槽体、端部碎石和可通行的空段。全段 251 个采样与上一版一致，两段录像按 78 帧、251 帧解码核对。[试玩包](../Saved/GardenBuild/RainGardenWestWallReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenWestWallReview/RainGardenWestWallRoute.mp4) · [贴左实录](../Saved/GardenBuild/RainGardenWestWallReview/RainGardenWestWallLeftRolling.mp4)

## 统一西侧花槽和断石的扫描颗粒

[AI 目标、UE 同机位前后与近景放大](Evidence/RainGardenForecourtStoneCompare.jpg)

1. 在庭院主机位、花槽侧面和槽脚低机位比较四档。参考的石槽和倒伏碎石都有矿粒与孔隙，靠低处的苔痕更集中。Fab 的 Quixel 花岗岩面条目提供 Base Color、Normal 和 Roughness，可用于查看扫描资产的通道配置。本轮的花槽和碎石继续用工程内已有扫描和几何。[Fab 花岗岩面](https://www.fab.com/listings/6896fe23-db5a-427b-acd1-c826b38d43d3)
2. 在 `M_WeatheredWestTrough` 和 `M_FracturedSlate` 内共用 `T_CourtyardSlateMineralRelief`，让 UV0 在两个方向各乘 1.4。R、G 是去掉通道中值后的法线分量，B 是高通底色。把原有 Base Color、Normal 和 Roughness 分别接到三个 Custom 节点的 `Base` 输入。扫描 RGB 接 `Scan`，同一强度参数 `StoneMicrograin` 接三处。对应片段为[底色](../SourceArt/GateStudy/forecourt_mineral_color.hlsl)、[法线](../SourceArt/GateStudy/forecourt_mineral_normal.hlsl)和[粗糙度](../SourceArt/GateStudy/forecourt_mineral_roughness.hlsl)。
3. 花槽实例的 `StoneMicrograin` 设为 1.22，断石和支撑碎块共用的实例设为 1.05。各自原有的 `CourtyardFootMoss` 乘 1.14，苔色仍沿原有槽脚遮罩衰减。更新环境与两种水面反射后按相同机位复拍。
4. 在 1920 × 1080 图上，花槽选区 x165–297、y580–658 的横向亮度二阶差分平均值约从 4.40 到 6.71，中位亮度约从 69 到 70。断石选区的同一指标约从 4.77 到 6.09。细颗粒更明显，槽身依然比参考平整，槽脚薄苔在远处仍不够连续，断石边线也比参考圆钝。
5. 新 Windows 包独立启动加载庭院地图。全程 251 个采样、贴左 78 个地面采样和 11 条横向射线结果与上版逐项一致。两段视频分别解码核对 251 帧和 78 帧。[试玩包](../Saved/GardenBuild/RainGardenForecourtStoneReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenForecourtStoneReview/RainGardenForecourtStoneRoute.mp4) · [贴左实录](../Saved/GardenBuild/RainGardenForecourtStoneReview/RainGardenForecourtStoneLeftRolling.mp4)

## 用小幅波纹打散右侧浅水里的直线倒影

[AI 目标、同机位 UE 前后与浅水放大](Evidence/RainGardenApronRipplesCompare.jpg)

1. 比较庭院主机位、右侧贴水机位和横移机位。参考中近水的枝影随细波局部错开，反射的亮天和暗枝仍有清楚的界线。旧版右侧有竹影，但线条过直，暗岸和亮底有时混成一条灰蓝色带。
2. 在 `M_ApronReflectionView` 的镜像投影 Custom 中，在采样立方体之前加入[波纹坡度](../SourceArt/GateStudy/apron_reflection_ripples.hlsl)。将 `slope` 同时用于立方体反射方向和两张平面捕捉的 UV。主捕捉的偏移为 `float2(.78*slope.y + .22*slope.x, .48*slope.x)`；侧捕捉的水平分量取 `slope` 与相机右向量的点积。深度和岸线距离限制波纹范围，屏幕导数让远处的高频波纹淡出。
3. 在同一节点返回反射颜色前加入[枝影与亮底的对比](../SourceArt/GateStudy/apron_reflected_canopy_range.hlsl)。用清晰捕捉和局部模糊捕捉区分亮天与暗枝，再以岸线距离限制对比。正式实例 `MI_ApronReflectionView` 中 `ApronRippleAmplitude` 为 0.0025，`ApronCanopyRange` 为 0.87。现有平面图、反射立方体和池面网格继续使用。
4. 添加未连接的 Custom 输入时出现临时缺针警告。两条输入连好并保存后，另起游戏进程实拍，日志中没有材料编译失败。前后审片参数一致。中段水洼的第 98 百分位亮度约从 168 到 175，目标约 178。最近长水洼约从 106 到 108，目标约 125。贴水和横移仍能辨认竹影；最近水洼的宽灰带与目标的破碎亮面依然有差距。
5. 新版 Windows 包独立启动并加载庭院地图。全程 251 个采样和贴右慢滚 160 个采样与上次对应的记录一致。两段视频按对应帧数解码核对。慢滚时球影和水面的反光各自可见。[试玩包](../Saved/GardenBuild/RainGardenApronRippleReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenApronRippleReview/RainGardenApronRippleRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenApronRippleReview/RainGardenApronRippleSlow.mp4)

## 让右侧石板露出自然分段的浅洼

[目标图、同机位前后与近水放大](Evidence/RainGardenCrownedPocketsCompare.jpg)

1. 先从水网格的连通面确认，右下灰带对应世界 X≈14.53–16.40 m 的同一块水洼。从当前石板网格读取高度，在世界 X≈15.46 m 形成一道顺着铺地的浅起伏，在 X≈14.76 m 稍微抬高近端。试拍 1.4 cm 和 2.3 cm 两档。低档仍连成一块，2.3 cm 档分成约 X=14.84–15.39 m 和 15.43–16.40 m 两块。
2. 运行[浅洼脚本](../SourceArt/GateStudy/courtyard_apron_puddle_crown.py)。导入 `CourtyardCrownedRainPockets.glb` 和 `CourtyardCrownedRainPocketsShore.glb`，分别赋给 `Worn slate flags from entry to moon gate` 与 `Still rain on right side of gate apron`。只修改 215 个石板顶点的高度，Y≤1.94 m 完全一致，两份可见网格继续使用独立碰撞底板。每块水面用同一个水位按石面高度裁切，R 重存岸线距离，A 继续表水深。
3. 将同次输出的 `CourtyardCrownedRainPocketsDampMask.png` 接入 `M_WornSlateRain` 的 `World-space damp stone around the actual runnel mesh`。关闭 sRGB，使用 Masks 和 Clamp，盘点分界处是否还有潮湿过渡。更新环境与两份平面反射后对照主机位、贴水和横移机位。近水的连续灰带已分开，参考的倒影亮底和湿石斑驳仍更鲜明。
4. Windows 试玩包独立启动进入庭院。全程 251 个采样与右侧慢滚 160 个采样均与改前逐项一致。另沿更靠右的路线穿过分界附近约 3.81 m，160 次向下检测均命中，球心距碰撞面约 25.0–26.3 cm。两段交付视频分别解码核对 251 帧、160 帧。[试玩包](../Saved/GardenBuild/RainGardenCrownedPocketsReview/Playable/Windows/TouchAndTrigger.exe) · [全程实录](../Saved/GardenBuild/RainGardenCrownedPocketsReview/RainGardenCrownedPocketsRoute.mp4) · [右侧慢滚](../Saved/GardenBuild/RainGardenCrownedPocketsReview/RainGardenCrownedPocketsSlow.mp4)

## 整帧统一墙面、湿石与林径的光色

[目标、UE 同机位前后与门内外试拍](Evidence/RainGardenWholeFrameCompare.jpg)

1. 保持曝光和相机，分别对照基线、仅改白平衡倾向、两档联调。选中间档。在 `Court exposure` 的 `Color Gain` 将 RGB 调至 (1.05074, 1.02408, 0.98716)，全局分量保持 1。将 `Diffuse return above the courtyard approach flags` 从 850 降至 620.5，`Low window return along the east wet flags` 从 420 调至 537.6，`Glade rear skylight` 从约 2804.66 调至 3169.27。更新环境和浅水反射。
2. 原前景中段湿石选区的中位亮度约 88，改后约 85，目标约 82。左墙选区的蓝通道中位值由约 93 到 98，目标约 102。右侧湿石高亮第 98 百分位约从 110 到 117，目标约 154，区域中位亮度则从 58 降到约 55。门洞林径高亮约从 168 到 174，目标约 226。不同表面共用更一致的光色，两处高亮与目标仍有差距。
3. Windows 包独立启动加载庭院地图。全程和右侧慢滚的采样与上版逐项相同，两段录像分别解码核对 251 帧与 160 帧。固定机位和跟随镜头均能辨认球、湿石和前进方向。

## 先定门外来光，再刷新右侧浅水倒影

[AI 目标、同机位前后和门内外试拍](Evidence/RainGardenFinishCompare.jpg)

1. 在庭院主机位、右侧贴水、门槛和林径做基线、只改来光、来光加水材三组，共 12 张。相机、球位、曝光、石板和碰撞固定。只改来光时门洞已有改善，右侧水面的亮点基本维持原状。保留来光加水材的方案。
2. 打开目标地图，在 `Glade rear skylight` 将强度由约 3169.27 乘 1.28 至约 4056.66。在 `Distant woodland air` 将 Fog Emissive 的 RGB 乘 1.08。打开 `MI_WoodlandSkyClouds`，`CourtyardCloudValue` 设为 3.50208，`CourtyardEastSky` 设为 1.386。近竹维持暗边，门洞远处从同一机位读得更清楚。
3. 在 `MI_ApronReflectionView` 里将 `ApronPuddleAperture` 设为 34.51，`PlanarReflectionGain` 设为 42.24，`ApronHighlightCompression` 设为 0.0407。保存后按[立方体](../SourceArt/GateStudy/bake_reflection.py)、[平面倒影](../SourceArt/GateStudy/bake_apron_view.py)、[浅水的檐下立方体](../SourceArt/GateStudy/bake_apron_eave_cube.py)顺序重烘焙。固定机位下，右侧湿石亮度第 98 百分位从约 117 上升到 143，目标约 154。月门内林径高亮从约 174 到 186，目标约 226。近水的反射面积和石面起伏仍与目标有差距。
4. 重新捕捉存盘地图的固定帧，确认相机与球位数据和基线一致。全程及慢滚在存盘地图中重录，路径和贴地采样逐项匹配基线，两段视频分别核对解码 251 帧和 160 帧。Windows 包独立启动加载目标地图，退出码为 0。[启动日志](../Saved/GardenBuild/RainGardenFinishReview/PackagedPlay.log)

## 前景石板的细小起伏

[目标、存盘前后和低视点对照](Evidence/RainGardenStoneCompare.jpg)

1. 放大主机位球前的石板，同时用 108 cm 高度的审片镜头和贴水镜头检查。参考图的湿光沿石面小起伏破碎，现有版同一范围的石面更平。用 [纹理处理脚本](../SourceArt/GateStudy/courtyard_slate_cleavage_texture.py) 从 `StoneHeight.png` 提取中尺度高差。两档模糊相减得局部高度，RG 存水平斜率，B 存局部高度。
2. 导入 `T_CourtyardSlateCleavage`，关闭 sRGB，使用 BC7 和 Linear Color。按世界 XY 每 65 cm 平铺。在 `M_WornSlateRain` 的 Base Color 和 Normal 前接对应的 [底色节点](../SourceArt/GateStudy/slate_cleavage_color.hlsl) 和 [法线节点](../SourceArt/GateStudy/slate_cleavage_normal.hlsl)。在湿膜高光混合前接 [掠射补光](../SourceArt/GateStudy/slate_cleavage_glints.hlsl)，用石板边缘、湿润程度和屏幕导数限制高光。三条支路按世界 X 从 1710 cm 到 2080 cm 渐隐。
3. 第一轮加强法线使左前景亮度第 98 百分位由约 89 降至 85。第二轮降低法线幅度，改用同一张纹理调制局部湿光。比较 0、0.56、1.08，在 `MI_WornSlateRain` 保留 `SlateCleavage = 0.56`。高档在低机位显出较一致的斜纹。存盘对照中左前片高亮由约 88 升至 91，样区短尺度亮度变化由 7.17 升至 7.59，目标约为 113 和 12.66。效果主要在近景，参考中更明显的缺口与边缘起伏仍待通过石板轮廓解决。
4. 保存实例后刷新反射，复用原石板网格和碰撞。水边几何和球体半径沿用基线。全程及慢滚复测分别解码 251 帧和 160 帧，与上一版的路径及接地记录逐项一致。普通跟随镜头里石面改善比贴地视角轻微，球的接触仍可辨认。Windows 包独立启动进入目标地图。使用同一源图重跑脚本，输出与导入 PNG 逐字节一致。

## 石板破边与浅洼共用同一处高差

[目标、存盘前后、低视点和贴水机位](Evidence/RainGardenChippedCompare.jpg)

1. 从正式铺地 `CourtyardCrownedRainPockets.glb` 派生。在 [几何脚本](../SourceArt/GateStudy/courtyard_chipped_apron.py) 中，利用顶点色 B 识别板沿，沿相邻板面方向收进局部上缘并稍降高度，保留板沿下部。保留三角索引、UV 和顶点色。右侧三处低地只在 Y 大于 1.98 m 时下凹。
2. 用同一份石板几何重裁水面，保留深度 Alpha，再打包岸线距离并重算周围湿石遮罩。默认版改变 1419 个石板顶点，位移最大约 2.85 cm。X 小于 17.2 m 的右侧水网格面积约由 0.81 增至 0.93 m²。更宽的试拍版约 1.02 m²，贴地时几个石缝显得过宽，正式版取默认值。
3. 将新石板和 Shore 网格分别交给 `Worn slate flags from entry to moon gate` 和 `Still rain on right side of gate apron`。沿用两者已有的材质实例和独立路面碰撞。在 `M_WornSlateRain` 的湿边遮罩节点换成 `T_CourtyardChippedApronDampMask`，关闭 sRGB，使用 Masks 与 Clamp。刷新立方体和平面倒影。
4. 存盘主机位近洼选区的第 98 百分位亮度由 56 到 79，目标约 95。亮斑更清楚，选区的中位亮度仍为 37，靠外侧的灰暗面积还较大。整块右侧选区的第 98 百分位由约 140 到 138，改善集中在最近的浅洼。
5. 对照旧网格检查地面投影，24,514 个有投影面积的三角面均保留原朝向。重新录制过门全程和慢滚，两段视频分别核对解码 251 帧和 160 帧，路径及地面采样与上一版完全一致。Windows 包独立加载目标关卡，退出码 0。

## 月门后竹冠间的低空透光

[目标、UE 同机位前后和三处门内机位](Evidence/RainGardenSkyBreakCompare.jpg)

1. 用庭院主机位、门槛、林径和穿门后右望四个方向比较。第一轮尝试在提亮天空的同时将远雾后移 165 cm、消光乘 0.80。门洞中段亮度中位值约由 113 降至 100，放弃该处理，保留原雾。庭院全局曝光、实体灯和树冠网格沿用基线。
2. 在 `M_CourtyardOvercastSky` 的 Emissive Custom 中，将原输出赋给 `courtyardSky`，在后面接[低空透光](../SourceArt/GateStudy/woodland_sky_break.hlsl)。按朝林地方向和低仰角限制亮面，用原云层的密度打散其边界。天空亮面仍被实际树冠遮挡。分别观察 0、8.5、15 三档。在 `MI_WoodlandSkyClouds` 将 `WoodlandSkyBreak` 设为 15，保存后重烘焙环境与浅水反射。
3. 以相同机位和球位重拍存盘地图。门洞顶部选区的亮度第 98 百分位由约 197 到 212，目标约 238。中段树群的中位亮度维持约 113。增强主要集中在视线穿过枝叶能看到天空的区域。目标图里的林冠更高、通光范围更宽，当前场景的中低层叶片仍偏密。
4. 新 Windows 包独立启动进入目标地图，退出码 0。从存盘地图重录的过门全程和慢滚分别通过 251 帧和 160 帧的解码检查，路径与接地样本同上版。

## 疏开月门后遮挡林径的低叶

[整帧、月门细节和门后三个视角](Evidence/RainGardenApertureCompare.jpg)

1. 固定主机位依次隐藏七组叶网格，比较门洞里哪一片叶子遮挡最明显。需要处理的是 `Moon gate grove sapling leaves`、`Glade rear canopy` 和 `Glade low green understory`。最近两层竹和阔叶树干仍作为两侧框景。
2. [开口生成脚本](../SourceArt/GateStudy/courtyard_woodland_aperture.py)读取这三组正式网格。按实际摆放位置换算叶片在世界中的中心。沿林径一条略有弧度的区域疏开中低层叶片，向高处、外侧和远处渐隐。每次保留或去掉整片叶，保留的叶仍附着原枝。底层灌木用较低的修剪比例，防止露出秃土。
3. 默认版本分别去掉幼树叶 1427 片、后排树冠叶 1884 片、低灌木叶 60 片。宽档也做了主机位、门槛、林径和穿门右望四组试拍。宽档开口只略大，露出的细枝和远景暗底更多，采用默认档。两侧树干、地貌、灯光和雾都沿用基线。
4. 在目标地图按上述顺序替换成 `CourtyardOpenSaplingCanopy`、`CourtyardOpenGladeCanopy` 和 `CourtyardOpenGladeUnderstory`。沿用原材质与位置，演员保持无碰撞。刷新环境和浅水反射。在一致机位和球位下，门洞上部亮度中位值从约 142 到 152，目标约 148。中段高亮从约 183 到 191，目标约 226。视线更能穿过中间叶群，远层仍缺少能从中间看见的树干与林缘轮廓。
5. 重新执行生成脚本，确认三份 GLB 均与导入版本逐字节一致。独立启动 Windows 包确认加载目标地图，退出码 0。完成中断后的补录，过门全程 251 帧及慢滚 160 帧均通过解码检查，轨迹和接地样本与上版一致。

## 林径尽头的土坡和远树

[目标、存盘前后及三个林径机位](Evidence/RainGardenHorizonCompare.jpg)

1. 从庭院感觉门洞内缺少远树，从林径尽头则能看见低灌木和远处暗底之间断开。用[林缘生成脚本](../SourceArt/GateStudy/courtyard_woodland_horizon.py)在世界 X=52 m 之后生成一片渐起的土坡。以同一个地表高度函数放树根，保留原有林径及两侧灌木。
2. 将 `CourtyardWoodlandHorizonSoil`、`CourtyardWoodlandHorizonInnerTrunks` 和 `CourtyardWoodlandHorizonInnerCanopy` 导入 UE。在世界 `(5200, 0, 0)` cm、无旋转、单位缩放下放置。依次沿用 `Loam slope at the end of the woodland flags`、`Glade forked trunks` 和 `Glade rear canopy` 的材质。三个演员放在 `Target frame/03 Woodland beyond the gate/Horizon grove`，关闭碰撞。
3. 对照空底、内排、内外两排。两排遮掉了更多门洞上方的天光，定稿使用一排八株。第二次试拍把两棵树放到 X≈56.2 m、Y≈−0.77 m 和 X≈58.15 m、Y≈1.34 m，使林径尽头看得见交错的树干。保留原路面及灯光，刷新环境与浅水反射。
4. 存盘后以相同机位和球位重拍。门洞顶部的亮度中位值约为 144，目标约 148。门洞中段的高亮略增，实际仍可见偏灰的背景，与参考的穿透感有差距。
5. 三个正式网格从源文件重建后逐字节一致。Windows 包独立启动加载目标地图，过门全程与慢滚重录分别通过 251 帧和 160 帧解码。两段的轨迹和地面采样与上一版逐项一致。

## 雨后竹叶的亮度和综合色

[目标、UE 整帧与左庭院细节](Evidence/RainGardenFoliageCompare.jpg)

1. 锁定原曝光和灯光，在庭院主机位、左侧竹丛、门槛和林径试拍。先比较只压绿色倾向的处理，再把明度减幅限定到本身明显偏绿的部分。后一种能同时减弱左侧亮绿和叶丛与灰泥之间的跳变。
2. 在 `TargetFrame/FoliageTone` 的四个材质副本中，Base Color 接[叶色节点](../SourceArt/GateStudy/rain_foliage_tone.hlsl)，从原颜色计算绿通道对红蓝的差值。已有 Subsurface Color 和 Emissive 连线乘 `RainFoliageTransmission`。启用 Nanite 用途，并在独立游戏中复查新材质编译结果。
3. 为庭院实例设 `RainFoliageTone = 0.95`，有透射输入时设 `RainFoliageTransmission = 0.38`。门后实例使用约 0.490 和 0.723，保留林径两侧枝叶的明暗层次。共为 28 个目标地图演员替换对应槽位；保留竹株网格和原灯光。刷新主环境、檐下环境及浅水的平面倒影。
4. 主机位左侧竹丛及背景的选区内，亮度中位值由约 104 到 87，目标约 64。绿减红的第 98 百分位由 40 到 17，目标约 5。最靠近右侧浅水选区的亮度分布基本相同，右侧环境倒影中的叶色更收敛。林径中部亮度也略有下降，保留了轮廓，门洞高亮仍低于目标。
5. 同机位重拍后的相机和球位记录与基线一致。Windows 包独立打开目标关卡。新叶材质在打包和独立启动日志中没有编译失败或 Nanite 用途缺失。过门和慢滚分别核对解码 251 帧、160 帧，路线与接地采样和上一版一致。

## 左侧花槽与断石的接地

[目标、存盘前后、低机位与反向实拍](Evidence/RainGardenTroughCompare.jpg)

1. 从已有的压顶、断石和支撑网格出发，用[花槽边缘脚本](../SourceArt/GateStudy/courtyard_worn_trough_corner.py)在临路压顶上做六处局部磨蚀，保留底部 10 cm 的网格。压顶最大位移约 2.47 cm。把断石靠路的低端稍往下压，再以几处楔石补出承托形状。断石最大位移约 4.54 cm，支撑件增加三个碎块。
2. 在主机位、左侧近看、低视点和绕到后方四处，对比原样、轻度和重度。采用轻度。分别替换 `Dressed stone trough with seated coping`、`Fractured slate resting against the west trough` 和 `Knapped chips under the west slate` 的静态网格。沿用原位置、材质和独立碰撞，再烘焙反射。
3. 三个正式 GLB 重跑后逐字节一致。存盘后的主机位和球位与基线一致。较明显的改善在反向近看时，能读到石片在下方支撑。与目标比，正面能看见的断面仍偏小，槽脚的色差和苔痕仍较弱。
4. Windows 包独立启动加载目标地图。过门全程和慢滚重录分别解码 251 帧和 160 帧，路线和接地采样逐项匹配上一版。

## 西侧石材共用一张潮痕遮罩

[目标、存盘前后和三个近看机位](Evidence/RainGardenContactCompare.jpg)

1. 从已经摆好的 `CourtyardWestMossColonies.glb` 俯视烘出分布。R 通道表示靠近实体苔藓的区域，G 通道扩到周围湿石，B 通道取现有苔石扫描图的明度。在 [生成脚本](../SourceArt/GateStudy/courtyard_west_contact_mask.py) 保留实际摆放原点 X=15.50 m，输出范围 X=13.80–24.80 m、Y=−4.56–−1.26 m。
2. 导入 `T_CourtyardWestContactMask`，关闭 sRGB，使用 Masks 与 Clamp。将[石材接触节点](../SourceArt/GateStudy/west_stone_contact.hlsl)接入前景石板、花槽、断石和左墙露石材质的 Base Color，用同一个世界 XY 采样。苔色和潮痕分别随世界 Z 衰减。以此保留原石材明暗变化，让花槽下部和紧邻的铺地能接到同一处潮湿位置。
3. 比较原样、0.68 和 1.0。保留 1.0，作用范围由遮罩和离地高度限制。改动在低位和反向看更清楚。主机位仍能看见部分规则的槽脚线条，目标图里的苔色团块更密。保留原几何、碰撞和灯光，再刷新环境与浅水反射。
4. 重新生成遮罩与导入纹理的源 PNG 逐字节一致。同机位前后拍摄使用相同相机和球位。Windows 包独立启动进入目标地图，过门全程及慢滚分别解码 251 帧和 160 帧，路径和接地记录与上一版匹配。

## 右侧浅水的倒影源和薄边

[目标、存盘前后及三个近水机位](Evidence/RainGardenDrainageCompare.jpg)

1. 以正式水网格的顶点为采样点，从主机位投到 1920 × 1080 游戏画面和镜像捕捉。近水采到东墙压顶、立柱附近和竹丛间的低空。向捕捉临时加两种亮区，分别在东侧 Y=548 cm 和 Y=565 cm 试拍。较宽的亮区削弱暗枝，较窄的亮区只改了少量像素，两个方案都未进正式捕捉。用[倒影烘焙脚本](../SourceArt/GateStudy/bake_apron_view.py)的可选参数另存测试纹理，正式纹理和投影参数沿用原值。
2. 在 `M_ApronReflectionView` 中，Opacity 的原浅岸透射之后乘[薄边系数](../SourceArt/GateStudy/apron_clear_water_edge.hlsl)，Emissive 的反射合成中接[近岸反射系数](../SourceArt/GateStudy/apron_clear_water_reflection.hlsl)。水深和离岸距离来自水网格通道。浅岸减少发灰的亮层，斜俯视时逐渐降低浅水漫亮。较深处留出可辨认的枝影与亮天。
3. 在主机位、近水、沿水面和横移四个角度试 0、0.66、1.0。给 `MI_ApronReflectionView` 设 `ApronEdgeClarity = 0.66`。最近水面附近第 90 百分位亮度约由 79 到 74，第 98 百分位从 116 到 113。变化主要在偏浅的亮层，水洼中心的反光和位置保持稳定。参考图里的水面还更宽，局部水光与湿石高光的方向也有差距。
4. 正式素材重拍时，比较前后的相机和球位数据一致。Windows 试玩包独立加载庭院地图，新水材质在打包日志中没有编译失败。过门和慢滚分别解码 251 帧、160 帧，轨迹和接地采样与上版相同。

## 右侧浅洼沿排水方向连贯

固定机位对照显示，旧版水面分得过散。只提亮时，零碎的反光仍像分离的贴片。沿右侧低处做浅洼后，前后几段水连起来，保留横向石脊打断水线。试了常规和加宽 30% 两档。加宽档在低视点过于抢眼，正式关卡采用常规档。和目标图相比，积水周围湿石的粗糙度变化仍偏少，部分反射发白。门内的亮部和树林疏密也仍有差距。[整图与局部对照](Evidence/RainGardenDrainageCompare.jpg)

1. 在装有项目脚本依赖的 Python 环境运行 `python SourceArt/GateStudy/courtyard_east_drainage.py`。输入为已有的 `CourtyardChippedApron.glb`。沿世界 X14.72–22.02 m 设置浅洼断面，最多压低约 2.2 cm，Y ≤ 1.76 m 的顶点完全相同。传入 `--trial` 可同时生成更宽一档。输出同源石面、水面、带岸线和水深顶点色的 Shore 网格及湿边遮罩。[源脚本](../SourceArt/GateStudy/courtyard_east_drainage.py)
2. 在 UE 导入 `CourtyardEastDrainage.glb` 和 `CourtyardEastDrainageShore.glb`。在地图中找到 `Worn slate flags from entry to moon gate` 和 `Still rain on right side of gate apron`，分别替换这两者的显示网格。保留变换与材质覆写，确认两者仍关闭碰撞，由原场景碰撞支撑球。导入 `CourtyardEastDrainageDampMask.png`，关闭 sRGB，压缩选 Masks，寻址选 Clamp。在 `M_WornSlateRain` 中找到实际水沟的世界空间湿边纹理输入，换上该遮罩。
3. 保存地图与材质并重烘焙三组倒影。在同一机位使用 [审片脚本](../CaptureRainGardenTarget.cmd) 截图，通过默认跟随相机复查从出生穿过月门、进入林径和右侧慢滚。固定帧与跟随镜头都通过后再打包。
4. 本版复测通过 Windows 打包与脱离编辑器启动，加载目标地图并正常退出。引擎运行态的全程录像 251 帧、慢滚 160 帧，各次向下查询均命中，采样与改前一致。另测按 R，球从 X≈14.99 m 回到出生点 X≈9.23 m。慢滚到局部亮反射时，球底暗边与倒影有时仍会分成两块，视觉上有轻微悬浮感。物理复测和这一处画面观感分别记录。
