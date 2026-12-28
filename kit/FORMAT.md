数据约定
保留示例的十个顶层字段。format 固定 keqing.motion/1，unit 固定 frame60。name 1 至 40 字，duration 是末帧号 1 至 3600，poster 在 0 到末帧之间。loop 为布尔值。curve 可选 smooth 单调三次、linear 线性或 step 保持。events 为阶段标记数组，每项如 {"frame":18,"name":"蓄力"}，名称最多 24 字，可用空数组。
root 表示整人位移。bones 每个键为原骨名，值含 r 局部角度增量或 p 相对父级位移，二者可并用。每条轨道为非空的 [[帧号,X,Y,Z],…]，帧号严格递增且为范围内整数，数值范围 ±3600。首尾之外保持最近键，未写轨道取零。要保持一段姿势，写两个相同值的键。角度不自动抄近路，跨越 180° 时请连续写角度。
例如 "RightForeArm":{"r":[[0,-15,0,0],[20,-105,0,0],[50,-15,0,0]]} 表示屈肘再放松。root 可用 [[0,0,0,0]]。p 与 root 均为模型单位，人物高约 42。正面时 +X 朝屏幕右侧（角色左侧），+Y 向上，−Z 向前。旋转在 Y 向下的原模型空间计算，单位度，矩阵 Rz·Ry·Rx。手臂和大腿向前抬通常用负 X，屈肘用负 X，屈膝用正 X，低头用正 X。右臂向外展开用正 Z，左臂相反。双臂原始外展约 22.5°。

常用骨骼
Root 整体朝向，AllBody 骨盆，Body 腰，UpperBody 胸，AllHead 颈，Head 头。Body 不带动腿，AllBody 会带动全身。左右按角色本人区分。RightArm → RightForeArm → RightHand 为右上臂、前臂、手腕；RightLeg → RightLowerLeg → RightFoot 为右大腿、小腿、脚。左侧改前缀为 Left。RightHairTie、LeftHairTie、Skirt 可手动做跟随。完整名称在 rig-names 数据段，网页「骨骼表」能看父级。肘膝补块和袖口自动适配，通常无需操作辅助骨。此工具不自动锁脚或模拟布料，请自行打键。
