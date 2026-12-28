# 刻晴 · 宽剑回旋斩

**[下载完整可编辑 HTML](https://github.com/seemfhu/useme/raw/refs/heads/main/final/Result.html)**　[动作数据](final/Final.json)　[整合与审核](final/review.md)

下载后离线打开。点「八图审片」选图，左边看原片匹配帧，右边看模型。菜单底部有离肩、蓄力、回旋和收斩的分段慢放。点「俯视」检查转身方向，选中三方块宽剑后点「轨迹」查看剑尖。

**本轮基准**　采用 1 号 [带剑稿](results/01/Sword-01.json) 的起手和收剑，G148–168 的右肘朝前、右手跨胸搭左肩已经确认，保持原样。从 G169 重做离肩路线，G191 起以 3 号 [带剑稿](results/03/Sword-03.json) 补齐，整合时重做逆时针旋身、贴地横斩和回稳。以 [final/](final/) 为继续修改的起点。旧的 reference/Sword-01 和下表的初稿仅供追溯。

## 初始分工

在新对话说「请查看绑定的 seemfhu/useme 仓库，你是 1 号子代理，请执行动作的编辑」。其余三次只换编号。所有人先读 [执行规则](AGENTS.md)，按自己的任务书实际摆姿、检查并回传。只打开自己的输出目录写入，四人可同时工作。

|派单|原片帧 S · 含首尾|全局帧 G|本段末帧 L|回传|
|---|---|---|---|---|
|[01 起势与重劈](tasks/01.md)|0–80|0–160|160|results/01/action.json|
|[02 收剑与反扫](tasks/02.md)|80–150|160–300|140|results/02/action.json|
|[03 蓄力与再击](tasks/03.md)|150–225|300–450|150|results/03/action.json|
|[04 末扫与回稳](tasks/04.md)|225–290|450–580|130|results/04/action.json|

[原片画面](reference/source.mp4) · [全段分镜](reference/poses.md) · [整合审核](REVIEW.md) · [署名与许可](kit/CREDITS.txt)

时间从零开始。原片 30 fps，最后一张是 S289，S290 只表示结束。工坊为 60 fps，G=2S，L=G−本段起始 G。三处共享姿势只计一次。原片为用户提供的动作参考，已移除声音。沿用用户提供的 V14 B 工坊，新增分镜、时间表和制作工具。可授权的模型改编部分沿用 CC BY-NC-SA 4.0，仅供非商业学习。
