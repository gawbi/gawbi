<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-light.svg" />
  <img width="100%" alt="김광빈, 로봇 학습과 Sim-to-Real" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-dark.svg" />
</picture>

<sub>Robot learning for the factory floor: Isaac Sim / MuJoCo digital twins, ACT imitation learning on real arms, and finding out why sim-trained policies fail on hardware. Second track: defense AI. Results are tagged REAL / SIM / DATASET.</sub>
</div>

<br>

**AI 네이티브 인재가 로봇으로 현장 문제를 풉니다.**

김광빈, 한성대학교 빅데이터트랙/AI응용학과(2027년 8월 졸업 예정). 지원 분야는 **제조 현장 로봇 학습(Sim-to-Real: 용접, 빈피킹, 조립)**이고, 두 번째 분야는 방산과 감시 AI입니다.

| 분야 | 대표 결과 | 검증 |
|---|---|---|
| **로봇 학습** | [PlugBot](#plugbot): SO-101 팔이 흔들리는 갑판에서 실물로 꽂기. 사람 시범으로 배워 20/20, 시뮬레이터 화면만으로 배워 19/20 (시도마다 판정 파일, 95% 하한 84%, 76%) | ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) |
| **용접 로봇** | [레이저 가상용접 팔](#weldbot): 제 몫은 레이저 홀더 설계(출력해 실물 시험), ACT 영상 변형 재학습(오프라인 검증, 실물 비교 전)<br><sub>팀 과제, IRC 2026 본선 진출</sub> | ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square) |
| **Sim-to-Real** | [카메라 자율주행](#track) (팀 과제): 시뮬레이터 10/10 완주 모델이 실차 커브 4곳에서 모두 이탈. 원인을 반사, 바퀴 회전(효율 0.43), 곡률(0.35 → 0.64, 사람 운전 0.60)로 하나씩 측정. 고친 모델은 실차 미시험 | ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) |
| **방산, 감시 AI**<br><sub>두 번째 분야</sub> | [대드론 감시 비전](https://github.com/gawbi/cuas-vision) (데이터셋 평가), [UAV, UGV 센서 변조 탐지](#haegeum) (합성 데이터) | ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) |

시간의 한계는 AI로 돌파하고, 기술의 한계는 직접 들이받아 뚫어냅니다.

포트폴리오: [gawbi.github.io/lab](https://gawbi.github.io/lab/)

<br>

### 수상과 경력

- **2026.11** 동남권 멀티도메인 모빌리티 비즈니스 해커톤 **본선 우수상(공동 2위, 107팀)**, 부산테크노파크원장상, [PlugBot](#plugbot), 팀장
- **2026.12** 교육부 매치업 심화과정 경진대회 로봇 분야 **2관왕**(포스터 최우수상, 실무보고서 우수상), [카메라 자율주행](#track), 팀 과제, [수상 사진](https://github.com/gawbi/gawbi/blob/main/assets/matchup-award.jpg)
- **2026.12** [Physical AI Hackathon Korea](https://luma.com/wjdcuwk4) (Agora × Rokid) **2위**, 개인전, [Factory HUD](#hackathon)
- **2026.12** Build with Qwen: AutoRAG Hackathon 아이디어 트랙 **우수상**(400명 중 최종 3위), [큐웬 로봇](#hackathon)
- **2026.12** [Ralphthon Physical](https://ralphthon.org/physical/t/61f165768082) (Team Attention) Track 1 (Codex × Robot Arm) **3위**, [WABBIT](https://github.com/gawbi/dreamrobot), 3인 팀, [요약 영상(72초)](https://youtu.be/Ler8Z9e_vRE), reBot RS 로봇팔로 카메라 물체 인식 Pick & Place 실물 성공
- **2026.12** 차세대통신 x 융합 창업 아이디어 경진대회 **AWS 특별상**(66개교 131팀 참가), [로보캐스트](#hackathon), 4인 팀 도플러 팀장
- **2026.11\~12** **인턴** 퓨처렉스 AI연구소(6주), 화낙(FANUC) 로봇 빈피킹을 목표로, 카메라로 잰 부품 위치를 Isaac Sim에 옮겨 집기 시뮬레이션(실물 로봇 연동 전). [rotor-bin-picking](https://github.com/gawbi/rotor-bin-picking), [lite6-bin-picking](https://github.com/gawbi/lite6-bin-picking)

<br>

'로컬 미니멈(Local Minimum)에 빠진 건 아닌지', '보상 해킹(Reward Hacking)이 발생한 건 아닌지' AI의 결과물을 누구보다 날카롭게 의심합니다. 그래서 아래 숫자마다 시뮬레이션인지 실차인지, 어디까지 확인했는지 같이 적었습니다.

![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) 실물 로봇 &nbsp; ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) 시뮬레이션 &nbsp; ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square) 데이터셋 평가

<br>

<a name="plugbot"></a>

### PlugBot: 흔들리는 배에 혼자 충전 플러그 꽂기 ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[plugbot](https://github.com/gawbi/plugbot), [웹페이지](https://gawbi.github.io/plugbot/), [요약 영상(72초)](https://youtu.be/O8kFiWqt6co), 4인 팀 Land2Sea 팀장, 소프트웨어 전체 담당

<div align="center">
<a href="https://github.com/gawbi/plugbot"><img width="100%" alt="왼쪽은 사람 시범으로, 가운데는 시뮬레이터 화면만으로 배운 실물 SO-101이 흔들리는 소켓에 꽂는 장면. 오른쪽은 같은 동작을 Isaac Sim의 UR10e로 옮긴 시각화" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/plugbot-hero.gif" /></a>
</div>

플러그를 소켓에 맞춰 꽂는 삽입 작업을, 대상이 계속 움직이는 조건에서 로봇팔에 학습시킨 과제입니다. 배는 부두에 묶여 있어도 파도 때문에 계속 움직여서, 육상전원 케이블은 아직 사람이 직접 연결합니다. 값싼 SO-101 로봇팔에 사람이 원격조종으로 시범을 보여 ACT 정책을 학습시켰고, 같은 시범을 Isaac Sim 디지털 트윈에서 다시 그린 화면만으로도 학습시켰습니다. 배 위에서 정지 소켓과 흔들림 갑판에 각각 20번씩 실물로 시험했습니다. 매 시도를 사람이 녹화 화면에서 성공이나 실패로 판정했고, 판정마다 기록 파일(`result.json`)이 남습니다.

| 학습 데이터 | 정지 소켓 | 흔들림 갑판 |
|---|---|---|
| 사람 원격조종 시범 | 20 / 20 | 20 / 20 |
| Isaac Sim 트윈 화면만 | 20 / 20 | 19 / 20 |

- 20번 모두 꽂아도 95% 신뢰수준에서 성공률 84% 이상이라는 정도까지만 말할 수 있습니다(19/20이면 76% 이상). 두 정책의 차이도 40번씩으로는 가리지 못했습니다.
- 트윈으로 배운 모델이 매번 소켓 오른쪽 아래 5 mm에 박혔습니다(현장에서 본 것이고 판정 파일은 없습니다). 무작위 실수라면 방향이 늘 같을 리 없어서 가상 카메라를 의심했고, 후보 카메라를 실물 화면 옆에 나란히 렌더해 맞춘 뒤 다시 학습하자 꽂았습니다. 이때 카메라 보정과 학습 길이(1천 스텝)가 같이 바뀌어서, 대회 뒤 학습 길이를 같게 두고 따로 비교했습니다. 보정한 쪽이 시드 3개 모두 사람 시범에 더 가까웠습니다(1초 뒤 핀 끝 오차 40.2 mm 대 45.6 mm, 오프라인).
- MuJoCo에서 0.3초 뒤 소켓 위치를 예측해 꽂으면 6 cm 파도에서 88%, 지금 보이는 위치를 따라가면 46%였습니다(같은 파도 100번). 같은 실험을 Isaac Sim 물리로 옮기면 따라가기도 100%가 나와 재현되지 않았고, 원인은 아직 모릅니다. 이 예측 제어기는 실물 정책에 붙이지 않았습니다. MuJoCo 결과표는 버전을 3.17.0으로 고정해 CI가 푸시마다 다시 돌려 확인합니다(4.2.0에서는 같은 시드의 30번짜리 결과표에서 따라가기가 15번에서 21번 성공으로 달라져, 접촉 계산에 민감한 숫자라는 것도 저장소에 적었습니다).
- 코드는 AI 코딩 에이전트와 같이 짰습니다. 무엇을 만들지, 실험을 어떻게 할지, 무엇을 성공으로 칠지는 제가 정했고 하드웨어 디버깅도 직접 했습니다. 에이전트가 내놓은 숫자와 해석은 기록 파일과 대조해 틀린 것을 버렸습니다.

<br>

<a name="weldbot"></a>

### 레이저 가상용접 팔 (IRC 2026 매니퓰레이터) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square)

[irc2026-weldbot](https://github.com/gawbi/irc2026-weldbot), [트러블슈팅 기록](https://gawbi.github.io/irc2026-troubleshooting/), [요약 영상(69초)](https://youtu.be/ggvddb2XSjA), 팀 뉴트로 아크, 본선 진출

사람이 리더 팔로 용접 동작을 시연하면 ACT가 따라 배우고, SO-102 팔이 레이저 포인터로 용접선을 따라갑니다. 실제 아크 용접은 하지 않습니다. 원본은 팀 저장소(donghee-ai/irc2026)라 커밋 대부분이 팀원 계정입니다. 텔레옵 시연 수집과 실물 실행과 분석은 팀원이 맡았고, 제가 맡은 부분은 팔 끝의 레이저 홀더 설계와, 화면이 조금만 달라져도 출력이 흔들리는 ACT를 덜 흔들리게 하는 영상 변형 학습이었습니다.

- 레이저 토치 홀더의 첫 출력 세트 7개(SO-101 체결 베이스, 축소 토치 모양의 레이저 홀더 일체형, 서보 레버와 집게 혼 결합부, 레이저 지름 확인 게이지 등)와 v3 초안을 STL로 설계했습니다([hardware/before_laser](https://github.com/gawbi/irc2026-weldbot/tree/main/hardware/before_laser), 제 계정 커밋). 출력해 보니 모터가 용접판에 부딪혀서, 팀원과 아이디어를 나누며 다시 설계한 것이 대회에 쓴 최종 엔드이펙터입니다.
- 팀원이 실물로 48번 돌린 기록에서 같은 모델이 오전에는 되고 저녁에는 대부분 실패했습니다. 팀원의 분석으로는 출력 차이의 대부분(10.0° 중 8.4°)이 손목 카메라 화면에서 나왔지만 밝기와 색을 맞춰도 0.6°만 바뀌어, 밝기 탓은 아니었습니다(판과 지그 고정을 의심, 아직 측정 전).
- 원인을 다 찾지 못한 채, 오프라인에서는 밝기 +20%나 흐림만으로도 오차가 1.5\~1.7배로 커지는 것을 보고 영상 변화 전반에 덜 민감하게 만들기로 했습니다. PC에서 카메라 영상과 시연 에피소드에 밝기, 흐림, 잡음 같은 변형을 넣어 다시 학습했고, 판 자리별로 떼어 둔 검증 시연으로 잰 오프라인 스트레스 시험(16개 조건)에서 가장 나쁜 배율이 ×1.02\~1.05로, 기존 모델들의 ×1.07\~1.68보다 낮았습니다(기존 모델은 오래 학습할수록 배율이 커짐, [docs/ROBUSTNESS.md](https://github.com/gawbi/irc2026-weldbot/blob/main/docs/ROBUSTNESS.md)). 기존 모델은 학습에 쓴 시연으로 잰 값이라 조건이 완전히 같지는 않고, 실물에서 좋아지는지는 아직 비교하지 못했습니다.
- 다음 계획: 리더 팔 시연은 사람 팔과 관절 구성이 달라 고르지 않았습니다(같은 판 자리에서도 손목 굽힘이 45°까지 차이). 그래서 용접도 자율주행 과제처럼 Isaac Sim 합성 데이터와 도메인 랜덤화, DAgger로 학습해 보려 합니다.

<br>

<a name="track"></a>

### 카메라 자율주행 Sim-to-Real ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square)

[track-digital-twin](https://github.com/gawbi/track-digital-twin), 팀 과제, 교육부 매치업 심화과정 경진대회(로봇 분야) 포스터 부문 최우수상, 실무보고서 부문 우수상

팀 과제 중 제가 맡은 부분은 Isaac Sim 디지털 트윈과 Sim-to-Real 진단입니다. 과제는 Raspberry Pi 5 차량이 카메라 한 대로 田자 트랙을 달리며 표지를 읽고 출발점으로 돌아오는 것이고, 최종 차량 소프트웨어와 12월 4일 시연 기록은 팀원 저장소 [AutoMobile](https://github.com/Edwin29/AutoMobile)에 있습니다.
트랙을 Isaac Sim에 옮겨 놓고 카메라 영상만 보고 운전하는 CNN을 학습했는데, 시뮬레이터에서는 10번 모두 완주한 모델이 실제 트랙에서는 커브 4곳에서 전부 벗어났습니다. 그 차이를 하나씩 찾았습니다.

- 실차가 벗어난 곳은 모두 조명이 매트에 반사되는 모서리였습니다. 같은 모델에 반사, 밝기, 모터 차이를 넣으면 시뮬레이터에서도 5번 모두 1m 안에서 이탈했습니다.
- 시뮬레이터의 바퀴는 제자리 회전을 명령의 3~9%밖에 재현하지 못했습니다. 실차에서 잰 회전 효율(0.43)로 스키드 조향 모델을 다시 만들었습니다.
- 처음에는 회전 값만 보고 "세 모델 모두 사람의 절반만 꺾는다"고 판단했다가, 차가 그리는 곡률(회전 ÷ 전진)로 다시 보고 바로잡았습니다. 덜 꺾는 건 합성 데이터만 쓴 모델 하나였고, 반사와 가혹 조건을 넣은 합성 데이터로 다시 학습하자(A5b) 커브 곡률은 사람과 비슷해졌습니다. 다만 반사, 밝기, 모터 차이를 한꺼번에 넣은 가혹 조건은 아직 5번 모두 실패합니다.
- 최종 시연 차량은 팀원이 자체 시뮬레이터에서 DAgger로 학습한 모델로 달렸고, A5b는 그 최종 비교의 [기준 모델](https://github.com/Edwin29/AutoMobile/blob/main/lab/cnn_finetune/results/DAGGER_REPORT.md)로 쓰였습니다. 그 전에 A5b를 차선 모델로 넣은 실차 주행도 67회 기록돼 있고, 5회가 출발점 복귀로 끝났습니다(지도 정합과 교차로 판단을 함께 쓴 주행). A5b만으로 달린 실차 기록은 없습니다.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-light.svg" />
  <img width="100%" alt="실제 커브 사진에서 모델이 그리는 곡률: 합성 데이터만 0.35, 반사, 가혹 합성 0.64, 실제 데이터만 0.78, 사람 운전 0.60" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-dark.svg" />
</picture>
</div>

<br>

<a name="hackathon"></a>

### 12월 해커톤 수상작

- **[Factory HUD](https://github.com/gawbi/rokid-factory-voice)** (Physical AI Hackathon Korea 2위, 개인전): Rokid 안경 음성으로 Agora 대화형 AI, MCP, ROS 2를 거쳐 Isaac Sim 가상 공장 로봇을 움직이는 관제 데모입니다. [시연 영상](https://www.youtube.com/watch?v=1l-4XGiMBTY), [요약 영상(72초)](https://youtu.be/sJFBdUTT2vU)
- **[큐웬 로봇](https://github.com/gawbi/qwen-robot)** (Build with Qwen 해커톤 우수상): 규칙 문서 한 줄을 고치면 재학습 없이 행동이 바뀌는 돌봄 로봇팔입니다. 지시문 20개를 세 번 풀어 58/60, 약통을 잘못 옮기려 한 계획 8건은 모두 코드 검증에서 걸렸습니다(계획 단계의 결과이고 실물 성공률은 재지 않았습니다). 로봇 없이 모의 모드로 도는 테스트 90개를 CI가 돌립니다. [시연 영상](https://www.youtube.com/watch?v=lP3iSZy_QkQ), [요약 영상(67초)](https://youtu.be/wo8Mqb1pdJQ)
- **[로보캐스트](https://github.com/gawbi/robocast)** (차세대통신 x 융합 창업 아이디어 경진대회 AWS 특별상, 팀장): 기지국이 0.3~1초 뒤의 지연과 끊김을 예보해 로봇이 미리 대비하게 하는 통신 예보입니다. 2초 끊김 시뮬레이션에서 예보를 받으면 성공률이 76.9%에서 98.2%로 올랐습니다(조건당 3,072회). 실제 로봇과 실제 통신망에서는 재지 않았습니다. [요약 영상(72초)](https://youtu.be/i_Rzb7Ia3CI)

<br>

<a name="haegeum"></a>

### UAV, UGV 센서 변조 탐지 ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[haegeum-addon](https://github.com/gawbi/haegeum-addon), DAH 2026 국방 AI 해커톤, 팀 해금의 방어 모듈과 공격 시뮬레이션 부분

UAV, UGV 센서가 조작됐는지 VAE 재구성 오차로 잡는 ROS2 모듈입니다. 공격을 만드는 에이전트(Red Agent)를 따로 짜서 검증했고, 추론은 [CPU 스레드 1개, batch=1](https://github.com/gawbi/haegeum-addon/blob/main/benchmarks/README.md)에서 p99 0.119ms(UAV), 0.041ms(UGV)였습니다.

- UAV 모델에 학습에 없던 공격을 넣어 보니 GPS 동결과 재전송은 GPS와 IMU의 잔차로 모두 잡았지만, 전체 센서 동결은 하나도 못 잡았습니다(Recall 0). 20행이 똑같으면 복원이 가장 쉬워 점수가 정상보다 낮아지는, 단방향 임계값 규칙의 사각지대입니다.
- MuJoCo에서 UGV를 몰며 GPS 위치를 속여 보니 기존 피처 10개로는 거의 못 잡았고, GPS 위치와 휠 오도메트리의 잔차 2개를 더하자 드리프트와 동결은 모두 잡혔습니다. 고정 편향 4 m는 Recall 0.73에 그쳤고, 평지와 시드 하나 조건입니다.
- 예전에 보고하던 Recall 0.714는 모델이 놓친 것이 아니라, 공격이 들어가지 않은 윈도우까지 양성으로 센 라벨 탓이었습니다(미탐 707건 중 693건). 처음 적은 원인 설명이 틀려서 정정한 평가를 따로 적었습니다. 모두 합성 데이터와 시뮬레이션이라 실제 기체에서 같은 숫자가 나온다고는 말하지 않습니다.

<br>

### 휴머노이드 보행 강화학습 ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[robotics-rl-study](https://github.com/gawbi/robotics-rl-study)

PPO를 직접 짜서 CartPole로 확인한 뒤, Isaac Lab에서 Unitree G1의 평지 보행을 학습했습니다(4,096개 환경, 1,500 iteration, 약 27분).
발을 들어 올리는 보상(`feet_air_time`) 하나만 끄고 다시 학습해 보니, 넘어지는 비율과 명령 추종은 거의 같았고 발 미끄러짐 벌점만 32% 커졌습니다.
시드 하나로 본 결과라 아직 확정하지 않았습니다.

<div align="center">
<a href="https://github.com/gawbi/robotics-rl-study/blob/main/day5-g1-reward-experiment/notes.md"><img width="100%" alt="왼쪽은 기본 보상, 오른쪽은 feet_air_time을 끈 정책" src="https://raw.githubusercontent.com/gawbi/robotics-rl-study/main/day5-g1-reward-experiment/images/exp0_vs_exp1.gif" /></a>
</div>

<br>

### 말하고 걷는 상상부기 (캡스톤 준비) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

<img align="right" width="200" alt="상상부기 로봇 MuJoCo 시뮬레이션: 무게중심 확인, 후드티 비교, 원본 보행 정책으로 걷기" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/bugi-sim.gif" />

한성대 마스코트 상상부기 모양의 이족보행 로봇입니다. [Open Duck Mini v2](https://github.com/apirrone/Open_Duck_Mini)의 다리를 그대로 쓰고, 실물을 만들기 전에 MuJoCo로 외형부터 맞춰 봤습니다.
동상 비율대로 만들면 무게중심이 발 뒤로 가서 서지 못했고, 몸통과 머리를 앞으로 옮기고 배터리를 배 쪽으로 내려서 해결했습니다. 원본 보행 정책을 부기 무게 모델에 그대로 돌려 13초 동안 86cm를 걸었습니다.
실물 제작과 부기용 정책 학습은 다음 학기에 합니다. 학교 캐릭터를 쓰는 프로젝트라 저장소는 비공개입니다(캐릭터, 로고 © 한성대학교).

<br clear="right">

<br>

<details>
<summary><b>짧게 만든 것</b>: 해커톤 서비스, MCP 서버, 대회 기록</summary>
<br>

**[한줄회의](https://github.com/gawbi/hanjul)** (2026 DevFest AFK)
팀원마다 "화요일 오후 빼고 다 돼" 같은 문장 하나만 쓰면 모두 되는 시간이 나오는 회의 시간 잡기입니다. AI는 문장 해석만 하고, 겹치는 시간 계산은 일반 코드가 합니다. 해석 정확도는 아직 재지 않았습니다. [요약 영상(69초)](https://youtu.be/M5NCC5k0N-Q)

**[알바, 근로 권리 도우미 MCP](https://github.com/gawbi/labor-rights-helper-mcp)**
노동법 조문 327개와 판례 30건, 행정해석 59건을 찾아 주고 주휴수당, 퇴직금 같은 금액을 계산하는 MCP 서버입니다. 튜닝에 쓰지 않은 30문항에서 Recall@5가 0.80입니다(어절 BM25만 쓰면 0.10). [시연 영상(4분 46초)](https://youtu.be/2SGWWzJg8fY)

**[도로 균열 실링 가상 실험](https://github.com/gawbi/crackseal-sim)** (구리시 정책제안 공모전)
트럭에 얹은 UR10e가 균열을 메우는 과정을 Isaac Sim에서 따져 보고, 팔이 한 번에 차로 폭의 69%에만 닿는다는 결과로 계획을 고쳤습니다. [요약 영상(52초)](https://youtu.be/AqsKZ_4jKtI)

**[Isaac Sim 공장과 용접 시뮬레이션](https://github.com/gawbi/fanuc-factory-line)**
FANUC 로봇으로 가공, 용접, 빈피킹, 출하까지 이어지는 가상 공장 라인([fanuc-factory-line](https://github.com/gawbi/fanuc-factory-line))과, 용접 로봇을 네 가지 이동 베이스에 올려 본 시뮬레이션([weldsim](https://github.com/gawbi/weldsim))입니다. 둘 다 시뮬레이션이고 실물 로봇은 없습니다.

**[대드론 감시 비전](https://github.com/gawbi/cuas-vision)** (시각지능학습 기말 프로젝트)
공개 열화상과 가시광 650클립에서 드론, 새, 항공기, 헬기를 구분합니다. DINOv2에 LoRA를 붙여 균형정확도를 0.778에서 0.840으로 올렸고(시드 6개, 정답 궤적 기준), 실제 검출기가 만든 트랙에서는 아직 확인하지 않았습니다. 범위는 탐지, 식별, 추적까지이고 무기 조준이나 요격은 다루지 않습니다.

**[SEOUL MICROFACTORY](https://gawbi.github.io/seoul-microfactory/)**
Go2로 매장을 스캔하고 디지털 트윈에서 맞는 로봇을 고르는 프로젝트의 소개 사이트입니다. 아직 기획 단계라 수치는 비워 뒀습니다.

</details>

<details>
<summary><b>이전 프로젝트</b>: AI 생성 리뷰 탐지, 음성 딥페이크 탐지, 공부 기록</summary>
<br>

**[hc-roberta-cross-attention](https://github.com/gawbi/hc-roberta-cross-attention)**
수치 피처와 텍스트 임베딩을 Cross-Attention으로 합치는 분류기입니다. F1 0.9832가 나왔는데 TF-IDF만 써도 0.9744가 나와서, 점수 대부분이 데이터셋 자체의 단서에서 온다는 걸 같이 적어 뒀습니다.

**[voice-deepfake-detection](https://github.com/gawbi/voice-deepfake-detection)**
멜 스펙트로그램과 웨이블릿 스칼로그램을 두 채널로 넣은 ResNet-18입니다(해커톤). EER이 5.50%에서 3.80%로 내려갔지만 두 실험의 입력 길이와 배치가 달라서, 웨이블릿 덕분이라고는 쓰지 않았습니다.

그 밖에 [MENDAI](https://github.com/gawbi/MENDAI)(운동화 손상 탐지, 팀), [robotics-roadmap](https://gawbi.github.io/robotics-roadmap/)(로보틱스 공부 기록 사이트)가 있습니다.

</details>

<br>

<a name="private"></a>

### 비공개로 진행 중인 것

코드를 아직 공개하지 않은 작업입니다.

- **숙련 용접공 위빙 자동화** (산학 과제): 숙련공의 손기술을 로봇이 배워 재현하게 하는 과제입니다. Isaac Sim에서 UR5e 직선 경로 추종과 OPTi3 토치 장착, 리더 팔 원격조종을 다뤄 본 실습 코드는 [ur5e-welding-lab](https://github.com/gawbi/ur5e-welding-lab)에 공개했습니다. 나머지는 아직 올리지 않았습니다.

<details>
<summary>그 밖에 3건</summary>

- **VLM 보조 라벨링**: 로봇 과제의 성공/실패를 로컬 VLM이 먼저 판단하고 사람은 일부만 검토합니다. 연구실 발표 전입니다.
- **보상 기반 critic shaping 연구 인수인계**: 지도교수님 연구의 원본 결과를 다시 집계해 확인했습니다.
- **라만 스펙트럼 전처리** (2026.01~07): 선행 연구자의 RSGAN, RSBPCNN 구현을 이어받아 개선했고, 원 구현의 공개 동의를 기다립니다.

</details>

<br>

### 사용하는 도구

<p>
<img src="https://img.shields.io/badge/Isaac_Sim-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
<img src="https://img.shields.io/badge/Isaac_Lab-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
<img src="https://img.shields.io/badge/MuJoCo-1F2937?style=for-the-badge" />
<img src="https://img.shields.io/badge/LeRobot-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" />
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
<img src="https://img.shields.io/badge/ROS2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
<img src="https://img.shields.io/badge/Raspberry_Pi-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white" />
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" />
</p>

<br>

안 풀리는 문제 앞에서는 밥 먹는 것도 잊고, 안 되면 될 때까지 들이받는 박치기공룡입니다.
