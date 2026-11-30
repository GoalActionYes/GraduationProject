# 雨庭 · 写实样段 01

总评对象是球进入水区前的一段石路。请从玩法相机检查三处：破损石边的轮廓，湿石对天光的响应，滚动时球与地面的接触。首轮检验材质比例和实际网格，画面气氛单独评。

## 资产与复搭

| 用途 | 来源 | 处理 |
| --- | --- | --- |
| 不规则岸石 | Rico Cilliers，[Boulder 01](https://polyhaven.com/a/boulder_01)，CC0 | 下载 1K glTF、二进制网格及配套纹理。保留作者 UV 与材质。缩放后将部分体积埋入地面，沿庭院两侧错开摆放，关闭装饰碰撞。 |
| 铺地 | Dimitrios Savva，[Stone Floor](https://polyhaven.com/a/stone_floor)，CC0 | 取 2K Diffuse、DX Normal、Roughness。颜色用 sRGB，法线按 Normal Map 导入，粗糙度走线性通道。 |

原始文件放在 SourceArt/StoneStudy。下载时按 Poly Haven API 给出的 MD5 校验。对应导入目录为 Content/ThirdParty/StoneStudy。

1. 复制 L_RainCourt 作为独立审片关 L_RainCourtStoneStudy，保留物理底板、滚球和状态触发区。
2. 新建 M_PathWeathered 与 M_PathRain，用 Absolute World Position 的 XY 除以 180 作为采样 UV。原材质实物宽度约 1.8 米，跨石板连续采样。
3. 两版共用三张图。干石的底色和粗糙度乘数分别从 0.59、0.95 起调；湿石从 0.34、0.36 起调。用同一光照比较。
4. 给经过水区的铺装换湿材质。按球的直径检查石纹比例。将岸石放进 Scanned stone 分组，通过不同朝向、缩放和埋深打散重复。灰盒树冠和竹叶暂时移出样段。
5. 试玩时沿原路线接近水区。在玩家相机比较土、干石、湿石与水面，记录最先破坏真实感的一处。后续依次审视材质过渡、廊下冷暖与遮光、植被近景。

## 可委托与可自制的部分

Fab 候选为 Quixel 的 Mossy Forest Boulder，约 1.17 × 1.08 × 0.53 米，适合放在水边做与球同尺度的苔石；较小的 Mossy Forest Rock 适合石缝边缘。两个条目均待核对账号授权，样段当前使用上表的 CC0 扫描资产。[苔石](https://www.fab.com/listings/c790fa59-8a05-4d40-b645-3bc28eaf5982) · [小岩块](https://www.fab.com/listings/bf4d00a4-6f3b-4555-8c13-97b2f8b65d04)

建议把首次 Tripo 试制留给一个有明确剪影的旧石水钵，由总评决定形制。用同一机位比较模型轮廓、盆沿厚度和积水高度，再决定是否投入下一件。球面材质、泥水状态与涟漪继续由项目自行制作。


## 本轮实机总评入口

[左旧右新的同机位对照](Evidence/StoneStudyCompare.jpg) · [新样段原始实机帧](Evidence/StoneStudyPlayer.png)。UE 重载样段后核对了 42 个岸石实例。当前湿区仍有清楚的平面边界，棕色小块铺石尺度偏细，两侧岸石布置有重复感。下一次应先解决廊下开口光在积水里的长反射，再定近景模型与植被。
