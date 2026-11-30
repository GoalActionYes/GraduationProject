# 第一关月洞门 · 雨后石路复做笔记

独立包解压后，双击 MoonGateRain 文件夹里的 TouchAndTrigger.exe。已装 UE 5.8.4 的本机也可以用 [PlayMoonGateRain.cmd](../PlayMoonGateRain.cmd) 从源码试玩。点一下游戏窗口，按住 W 约半秒后松手，观察球底经过第一道横缝的瞬间。再往右带一点方向，沿浅沟慢滚，看门洞亮色在哪里被石脊截断。WASD 控制滚动，鼠标绕球观察，R 让球回到出生点并保留当前观察方向，Alt+F4 退出。制作时打开 `/Game/Game/Maps/L_MoonGateRain`，用“关卡另存为”创建自己的练习图。

[同机位前后对比](Evidence/MoonGateCompare.jpg) · [游戏窗口实时录像](Evidence/MoonGateLive.mp4) · [60 fps 逐帧实录](Evidence/MoonGateSlowRoll.mp4) · [石床剖面](Evidence/MoonGateProfile.png) · [同一帧的材质拆解](Evidence/MoonGateMaterialSteps.jpg)

## 1　先摆球、路和门

参考帧左下署名为中央美术学院《破镜重圆》。看画面时先遮掉字幕与黑边。球位于画面下部，远处开口是亮部，地板上只有几段反光能和远处接起来。在庭院里，月洞门承担这个亮开口，浅沟和石缝承担断续的反光。保留可旋转的游戏跟随相机。

对照同机位前后图，调整前，天空和球右侧的一整片反光同时抢眼，月门内侧与后墙明度接近。调整后，最亮的开口落在月门，第二处亮点落在球右前方的低石缝，石脊把两者之间的倒影切开。与参考帧相比，庭院的通道仍然较对称，前景遮挡更少，球的投影也更大。按正常速度转动鼠标时，请重点判断这种留白能否帮助你读路，以及是否显得过于整齐。

1. 在世界大纲选 `Porcelain ball`，球半径 50 cm，出生点为 (923, 0, 51) cm。路中段中心为 (1190, 0, 0.4) cm，铺装沿世界 X 方向延伸 4.84 m。先放一颗直径 1 m 的球作尺度参照。
2. 选球实例的 CameraBoom。Target Arm Length 设为 639.61 cm，Target Offset 为 (0, 0, 35)，Socket Offset 为 (0, 78, −59.25) cm，启用相机碰撞测试和 Use Pawn Control Rotation。FollowCamera 的相对旋转按 UE 面板 Roll、Pitch、Yaw 填 −0.71°、6.03°、−3.40°，水平 FOV 为 77°。
   在大纲选 `Opening look direction`，Pitch 设为 −12°，Yaw 和 Roll 为 0°。它的蓝图在开场的下一帧把本演员朝向交给玩家控制器，之后玩家用鼠标自由观察。从出生点实测，镜头位于 (285.03, 78.07, 160.36) cm，向下看约 5.95°。若镜头太低，先检查这个开场朝向，再检查臂长。
   可以复做一次失败版本。复制练习图并把臂长改为 590、Socket Offset 改为 (0, 78, −254)，相机相对 Pitch 改为 24°，开场控制器 Pitch 改为 −30°。开场看起来相近，向上转到俯仰上限时，两者的视野就分开了。旧配置在起点缩到离地 12 cm，球遮住月洞门。正式配置让地面和门同时留在画面里。
3. 用同一组相机参数打开旧样段 `L_RainCourtCloseup`。将球摆回同样的位置和旋转。导出的前后帧使用相同画幅；评材质和光照时先比较这一对。

## 2　让石板决定水在哪里

1. 在 Blender 4.5 LTS 打开 [MoonGatePath.blend](../SourceArt/GateStudy/DCC/MoonGatePath.blend)。Flagstones 集合里有 74 个可单独选择的石块或断片。隐藏 Water 集合，俯看排缝，再从路边看靠沟一侧怎样变低。
2. 选 `Flagstone_41`，在物体模式按 G、Z，输入 0.07。进入 Scripting 工作区，运行内置文本 `rebuild_water.py`，打开 Water 集合。抬高后的板面应露出来。若把它降回原位再重建，水面三角形数依次为 7,613、7,085、7,613。若要保留抬高的状态，选中这块石头，在 Scripting 中运行内置文本 `seat_edges.py`。它把 BuriedEdge 顶点组放回垫层，重新展开侧壁 UV。练习中 66 个底圈顶点回到 −1.6 cm，306 个面层顶点保持原位。用贴地角度检查侧壁与垫层的交接，再导出。[UE 内三阶段对照](Evidence/MoonGatePractice.jpg)
3. 另存自己的摆放，运行内置 `export_layout.py`。两份 GLB 写入该 blend 旁的 Exports。UE 内容浏览器新建练习目录，分别导入 EditedFlagstones 和 EditedWater 并保留顶点色。两个网格共用原点，替换时沿用样段演员的变换。
4. 用石面替换 `Runnel flagstones`，用薄水替换 `Pooled rain`。石板顶点色 R 是单块色差，G 是干湿梯度，B 是离板边的距离。水面顶点 Alpha 是局部水深。未改动的 GLB 往返 UE 后，石面有 42,542 个三角形，水面有 7,613 个，水深 Alpha 抽查覆盖 0–1。
5. 若想从高度规则重建整张石床，用装有 NumPy 和 Pillow 的 Python 运行 [build.py](../SourceArt/GateStudy/build.py)。源文件使用米，UE 使用厘米。水位在模型空间高 2.9 cm，水面另抬高 0.04 cm，加上演员偏移后位于世界 Z 约 3.34 cm。独立水层覆盖石床投影约 10.6%。

## 3　先做好干石，再调吸水和反射

1. 暂时在游戏内隐藏 `Pooled rain`。保持相机和灯位固定，给可见石板搭配同一组扫描底色、切线法线和粗糙度。只给底色开启 sRGB。先观察板面颗粒与侧壁，贴图的细节应与一米直径的球处于同一尺度。
2. 打开石材实例 MI_CleftShale。底层湿石上叠加源扫描高度图提取的中尺度片理。将 CleftRelief 调到 0，可看到石板轮廓仍在，局部高光变平。恢复为 0.43，CleftTint 取 0.39。DampHaloWidth 控制沟边受潮带宽度，WetDarkening 控制吸水后底色变暗的程度，DampRoughness 控制潮石高光。工作起点分别为 62 cm、0.25、0.50。每次只调一个值，在玩法相机看干石与潮石的分界。
3. 恢复薄水，打开 MI_CourtyardRainWater。朝月洞门左右转动镜头，水中亮部应随反射方向变化，在高石脊处断掉。ReflectionGain 调庭院倒影亮度，BallReflectionStrength 调水中球的近似轮廓，DripStrength 调檐滴扰动。取值依次为 1.36、0.85、0.08。ReflectedLightOcclusion 取 0.78，使球倒影范围内的环境高光减弱。先将每一项归零查看作用，再恢复样段数值。
4. 球材质实例 MI_BrushInk 在背面加了一笔短纹。BrushDensity 取 1.35，GlazeWarmth 取 0.30。球材质用清漆层叠在青瓷底色和釉下笔触之上。清漆强度 0.66，清漆粗糙度 0.24。跟踪深色笔触穿过高光的时刻，检查滚动是否能读出来。球纹遮罩使用 Masks 压缩，关闭 sRGB。主要石纹和球纹在本样段保留完整 mip，打包后另看一次笔锋。
   要自己重做球纹，先运行 [glaze_masks.py](../SourceArt/GateStudy/glaze_masks.py)，再运行 [kiln_landmarks.py](../SourceArt/GateStudy/kiln_landmarks.py)。前者按球面方向生成 2048 × 1024 遮罩，R 存笔触、G 存釉层厚薄、B 存细开片和铁斑；后者把背面的短笔添到 R 通道。将输出 KilnBrushMasks.png 导入练习目录，替换球材质的遮罩。站在正常玩法机位点按 W，比较画面前半圈和后半圈能否各找到一处持续移动的笔触。
5. 石面扫描来自 Rob Tuytel 的 [Rock 01](https://polyhaven.com/a/rock_01)，接续铺地来自 Charlotte Baglioni 的 [Stone Tiles 02](https://polyhaven.com/a/stone_tiles_02)。两套均为 Poly Haven CC0。源纹理和本项目的网格、遮罩生成脚本放在 SourceArt/GateStudy。

## 4　从门后布光，再检查水里映出了什么

1. 固定球和相机，将 `Late morning` 转到 Pitch −26°、Yaw 171°，强度 1.25。门后光沿着通路朝球的方向打。检查石板凸缘、球顶和门后竹竿的剪影。
2. 选 `Courtyard overcast fill`，强度 285，Specular Scale 0.72。选 `Soft daylight through moon gate`，强度 90，Source Radius 100 cm。门后墙材质实例 `MI_GateDaylight` 的 OpeningLuminance 取 2.75，`Damp air` 的 Fog Density 取 0.018。无需改整个工程的曝光设置。
3. 临时关闭门后补光，在同一个位置观察球前的水。重新开启后，亮处应主要指向门洞。若看见横贯整条路的白斑，先查灯照到的物体和材质粗糙度。若镜中竹竿与改过的实物对不上，再更新环境采集。
4. 在世界大纲展开 Moon gate study → Water controls。把 Eave drip A 或 B 的平面位置拖到自己的浅水里，Water reflection origin 放在浅沟上方。Water reflection lower corner 与 upper corner 给出环境盒在世界坐标轴上的两个对角。采集点要在盒内。
5. 先保存地图。在 Output Log 的控制台执行 `py E:/UE/Project/TouchAndTrigger/SourceArt/GateStudy/bake_reflection.py`。若工程在另一处，改为自己的脚本路径。等日志出现 “Moon gate reflection updated”，再重开地图。脚本隐藏水和球，采集庭院倒影，并将两个檐滴的位置写回材质实例。[采集脚本](../SourceArt/GateStudy/bake_reflection.py)
6. 若用“另存为”创建练习地图，脚本会在该地图旁创建同名加 _Art 的文件夹，并将本图的水绑定到里面的 MI_RainWater 和 T_RainReflection。实测把 A 移到 (1188, 123, 3.34) cm、采集点移到 (1227, 103, 14) cm，练习图读取了两组新值，原关卡、原实例和原倒影文件的哈希均保持一致。

## 5　让看得到的石缝和真正滚动的表面配合

1. 关闭 `Runnel flagstones` 和 `Pooled rain` 的碰撞。保留可见的细缝、磕口和侧壁。另选 `Rain road collision`，它和石面的位置、旋转、缩放相同。它的网格使用 Use Complex Collision As Simple，组件用 BlockAll，关闭 Visible 和 Cast Shadow。
2. 用 NumPy 和 Pillow 运行 `python sphere_support.py 自己导出的EditedFlagstones.glb`。在输入 GLB 旁取 ShelteredRollSupport.glb。若要另存一版，可加 `--output 自己的文件名.glb`。生成器以 2 cm 间距读石面，用半径 50 cm 的球求包络，再以约 4 cm 间距输出连续网格。中央窄带沿横向整平，让轻推 W 的球能直滚。重排场地边界时同步改采样范围。[碰撞面生成器](../SourceArt/GateStudy/sphere_support.py)
   在 UE 双击导入的碰撞网格，关闭 Enable Nanite Support，应用。打开 Collision Complexity，选 Use Complex Collision As Simple，再保存。把它交给练习图里的 `Rain road collision`。保留可见石面的 Nanite 配置。这一步很容易漏掉。曾在开启 Nanite 的隐藏网格上测到球已碰撞、球底仍与可见石面相隔 1.59 cm；直接用完整的球形包络网格后再按相同路线复测。
3. 在 `BP_RainReflection` 事件图看 Tick。Get Player Pawn 取得玩家，Is Valid 通过后，Get Actor Location 的 XYZ 接入 Make Linear Color 的 RGB，A 为球半径 50。Set Vector Parameter Value 写入 `MPC_MoonGateWater` 的 BallCenterRadius。关卡实例 Tick Group 设为 Post Physics。曾经在默认顺序看到 4.1 cm 的追随误差，改后实录 172 帧内最大误差小于 0.001 cm。
4. 向前慢滚并轻点 D，穿过石缝和沟边。若球底有亮线，查看同一帧球的外轮廓和可见板面。物理方面可从球心上方 6 cm 向下做半径 49.5 cm 的 Sphere Trace，忽略球自身，平地正常接触时探针移动约 6.5 cm。中心单根射线可能穿进裂缝。碰撞面的距离和可见网格的距离分别记录。
5. 水材质从水面沿反射方向求与球体的交点，将近似球影叠在庭院倒影上。球影随物理更新；釉下图案留在真实球面。材质把同一个 SphereCoverage 遮罩送到反射颜色、Specular 和 Opacity。只改反射颜色时，水面高光仍穿过球影，球底容易看成悬空。用相同机位关闭、恢复 BallReflectionStrength 检查交接处。

## 6　最后布置路缘，再录真人可操作的样段

先处理湿段与前后铺地的接缝。入口的 MI_EntryBroken 将 DampReachCm 设为 125、DampAmount 设为 0.68。出口 MI_ExitShort 的两值为 65 和 0.45。入口另将 ContinuationCm 设为 146、ContinuationStrength 设为 0.43。它把沟边相同的片理渐变到接续石板上，沿途减弱。制作材质时将 Pre-Skinned Local Position 送入 Vertex Interpolator，再用于像素阶段的法线计算。含法线的材质要在打包版检查实际编译结果。薄水的范围仍由石面高度决定。

若把整段道路平移或旋转，先记下新路中心和轴向。在 M_CleftFlagstones 材质图中，潮线按世界坐标、原中心 X = 1190 cm 计算；在 M_CourtLanding 中，出口末端按 X = 1714 cm、侧缘按 |Y| = 355 cm 判断。将新路面位置换回原道路的局部方向后再送入这两处计算。然后移动第 4 节的反射与檐滴标记，重新采集倒影。只重排几块石板时，可保留原道路坐标。

沿两侧摆压边石、竹丛和落叶。让落叶贴在实际石面，蕨根落在土里，保持低处石缝和前进方向有留白。镜头内的石缝填料和碎屑分别由 [joint_silt.py](../SourceArt/GateStudy/joint_silt.py) 输出，落叶按石面与水面高度摆放。加两簇竹枝时从花槽里的已有竹秆找生长点，检查手柄转镜头后的侧影。用 [Fern 02](https://polyhaven.com/a/fern_02) 与 [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01) 布置近侧花槽。蕨叶彩色图要配 Alpha，用双面 Masked 材质，并从门后逆光方向检查是否露出矩形叶卡。

重排石块后，先按第 2 节导出石面和水面，再按第 5 节生成碰撞。如果改动发生在竹叶和石缝周围，还要重建贴地装饰。在 SourceArt/GateStudy 目录打开终端，以下以自己的 blend 旁的 Exports 为例。将三行中的路径换成自己的导出路径。

```powershell
python sphere_support.py "D:/MyCourtyard/Exports/EditedFlagstones.glb"
python settled_litter.py "D:/MyCourtyard/Exports/EditedFlagstones.glb" --water "D:/MyCourtyard/Exports/EditedWater.glb"
python joint_silt.py "D:/MyCourtyard/Exports/EditedFlagstones.glb"
```

| UE 练习图中的演员 | 替换的网格 |
| --- | --- |
| Runnel flagstones、Pooled rain | EditedFlagstones、EditedWater |
| Rain road collision | ShelteredRollSupport |
| Wet bamboo litter | SettledBambooLeaves |
| Mineral joint fill、Slate joint chips | RainJointSilt、RainJointSpalls |

在各演员的 Static Mesh Component 里替换网格，沿用原有变换和材质覆盖。只有隐藏碰撞面负责承托球。将它关闭 Nanite 后保存网格，并按第 4 节更新练习图的庭院倒影。

在月门左侧花槽处，以可见的 `Carved planting trough 01` 为轮廓基准。其碰撞演员 `Roadside trough collision` 使用同一位置、转角和缩放。复制花槽网格作为碰撞专用件，关闭 Nanite，设为 Use Complex Collision As Simple，将组件设为 BlockAll 并隐藏。旧灰盒的方角比凿石槽伸得更远。沿左缘斜推球时，它曾在距离可见表面约 2 cm 处弹起。换成贴合可见花槽的形状后，同组 24、30、60 fps 路线的最大离面距离分别约为 8.0、8.6、6.6 mm。压着花槽斜边转向时仍有物理起伏。[俯视边界与实测曲线](Evidence/MoonGateTrough.png)

将竹枝、叶片、月门、花槽和扫描植石在独立包中各看一次。Nanite 网格的实际材质要编译 Used with Nanite 用法。扫描件在样段内使用本地扫描母材质 M_ScannedSurface，以及保留原贴图和静态参数的三个材质实例。通过组件的材料槽查找每个实例，编辑器和打包窗口用相同机位抽查纹理和叶片镂空。

分别做三次试玩：只按 W 直行，斜向经过水边，向侧面转动相机后按 R。最后从普通游戏窗口录一条慢滚，保留进入、跨缝和继续前行的连续过程。交总评时先播放短片，再用同机位静帧复核最出戏的位置。

## 7　从试玩回到制作判断

**先在正常播放速度看一遍。** [游戏窗口实录](Evidence/MoonGateLive.mp4) 只捕获最终独立包的游戏窗口客户区，1080p、30 fps，11.93 秒。游戏按真实时间运行，从落稳到越过浅沟，球心向前净移动 4.90 m，向右净移动 0.91 m。358 帧输出里有一帧沿用上一个窗口画面。

如需逐帧检查，打开 [60 fps 慢滚](Evidence/MoonGateSlowRoll.mp4)。片长 12.38 秒，1920 × 1080。约 1.4 秒球心越过入口接缝，3.9 秒到达右侧湿石，6.9 秒经过浅沟中段，10.7 秒接近第二处檐滴。第一次只看自己能否同时读出球底、石缝和前进方向。开场 1080p 画面里，直径 1 m 的球约占 187 像素。对照[慢滚中的四个球底局部](Evidence/MoonGateContact.jpg)，可以分清什么时候轮廓受暗部影响，什么时候水面亮边更明显。第二次暂停在最容易误判球离地的位置，再打开材质拆解图核对水面反光。例如在 7.7 秒，先沿球体左下缘看到它与凸起石脊相交，再看水中朝下的暗轮廓。到 11.3 秒，最亮的水沿靠近球底，仍容易把两者之间的亮边读成离地。总评时可以直接记下产生这种感觉的秒数，再决定是减弱水沿还是调整接触处的明暗。

这条逐帧影片同样来自独立打包版，W、A、S、D 通过引擎输入系统驱动物理球，摄像机使用关卡跟随臂。以固定时间步长每秒记录 60 张原始游戏画面，连续取其中 743 帧。抽样球心沿前进方向移动 4.83 m，向右净移动 0.85 m。实时运行速度需要单独测量。

**复现第一次起步。** 在 30、60、90 fps 的游戏窗口各重复两遍，按住 W 约 0.55 秒后松手，球都能跨过入口，两秒内前进约 1.36–1.59 m。更轻的一点受帧率和入口坡度影响。按 0.2 秒时，60 fps 下前进约 1.19 m，90 fps 下球先上坡再退回。需要对照球底时，可按 R，从同一个起点再来。

**怎样判断球的接触。** 在 24、30、60 Hz 各走直行、左偏、右偏三条路线，共记录 4,112 帧。逐帧测球心到 UE 实际石面三角形的最短距离并减去半径 50 cm。正值表示可见几何有间隙，负值表示轻微相交。本组极值为 −4.45 mm 至 +2.36 mm。九条路中，最大的第 95 百分位间隙为 +0.75 mm。几何误差很小的帧，仍可能因石面高光或球影而显得悬空，所以几何记录和正常速度试玩都要保留。

**用自己的石块验一次。** 我在独立工程副本抬高第 41 块石板 7 cm，重建两份可见网格、碰撞面和贴地装饰。30 Hz 测试时，球心经过该石附近的高度由 52.41 cm 升到 59.42 cm，两次均走过 4.75 m 以上。我再将底圈接回垫层，水面、饰物和碰撞导出的文件哈希都与修正底圈前一致。若你抬高石块后，球仍旧按原高度滚过，先检查 Rain road collision 指向的网格，再检查 Nanite 和碰撞复杂度。水面三角形数应从 7,613 降至 7,085。

### 打包版实时帧率

本机为 RTX 4060 Laptop GPU。Windows DX12，原生渲染比例 100%，关闭垂直同步。每组从普通打包程序启动，循环向前、转向、重置。表中最终版短测每组采 4,000 帧，剔除前 700 帧。高画质重复运行两次，两次读数分别列出。

| 输出分辨率 | UE 画质 | 平均帧率 | 第 95 百分位帧时 |
| --- | --- | --- | --- |
| 1920 × 1080 | Epic | 56.5 fps | 19.00 ms |
| 1920 × 1080 | High，两次 | 74.6 / 74.7 fps | 14.41 / 14.37 ms |
| 1920 × 1080 | Medium | 91.6 fps | 11.98 ms |
| 2560 × 1080 | High | 57.8 fps | 18.35 ms |

另以 1080p High 限制 30 fps 持续运行 21,600 帧，约 12 分钟。记录到 41 次球返回出生区，平均 30.0 fps，第 99 百分位帧时 35.04 ms。试玩时若要复核自己机器的帧率，在 Development 窗口用控制台运行 `stat unit`，再按同一路线慢滚一次。

最终压缩包解压后，分别用 1920 × 1080、1920 × 1200 和 2560 × 1080 启动，向两侧各绕球约 33°，俯看、斜滚，再按 R。三种画幅都能看见球和前方路面。俯视时月门接近画面上缘，回到开场仰角可重新判断远处方向。另用 1280 × 720 High，在源工程游戏窗口和解压的试玩包里送入同一串按键。四个对应时刻都能辨认球纹、石缝和月门。开场球心一致，滚到最后一次取样时两者相距约 4.6 cm。做材质前后对比时宜把球放回相同变换再截图。

如果在 Low 画质看到球像浮起来，先看球下方有没有投影。实测在 720p 保留其余 Low 设置，只在控制台执行 `sg.ShadowQuality 1`，入口的球影和浅沟里的接触暗部就能重新读出来。三组截图的球心位置一致，适合练习区分碰撞问题和光照问题。[同机位阴影对照](Evidence/MoonGateShadowQuality.jpg)

## 作品集里的素材署名

石板网格、局部水层、球形碰撞包络、釉下笔触、竹枝、落叶以及材质接线可在工程里查看和改动。以下外部素材来自 Poly Haven，可按原资产名追溯。

| 用途 | 作者与资产 |
| --- | --- |
| 石面颗粒、位移和接续铺地 | Rob Tuytel · [Rock 01](https://polyhaven.com/a/rock_01)，Charlotte Baglioni · [Stone Tiles 02](https://polyhaven.com/a/stone_tiles_02) |
| 庭院木构和墙面 | Charlotte Baglioni、Rico Cilliers · [Japanese Cedar Planks](https://polyhaven.com/a/japanese_cedar_planks)，Rob Tuytel · [Grey Plaster 02](https://polyhaven.com/a/grey_plaster_02) |
| 花槽泥土和植物 | eye-candy.xyz · [Forest Floor](https://polyhaven.com/a/forest_floor)，Rob Tuytel、Rico Cilliers · [Fern 02](https://polyhaven.com/a/fern_02) |
| 已有庭院岸石 | Rico Cilliers · [Boulder 01](https://polyhaven.com/a/boulder_01) |
| 花槽山石和远景环境 | Kless Gyzen · [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01)，Andreas Mischok · [Forest Slope](https://polyhaven.com/a/forest_slope) |

课堂参考使用作者提供的中央美术学院《破镜重圆》截图。公开获奖名单可查到同校同名作品，原片和此帧所在时间仍待核实。[2021 年赛事名单](https://www.shejijingsai.com/2021/12/749544.html)
