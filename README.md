<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-light.svg" />
  <img width="100%" alt="김광빈, 로봇 학습과 Sim-to-Real" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/banner-dark.svg" />
</picture>

<sub>Robot learning for the factory floor: ACT imitation learning on a real arm, Isaac Sim / MuJoCo digital twins, and finding out why sim-trained policies fail on hardware. Results are tagged REAL / SIM / DATASET.</sub>
</div>

<br>

실물 로봇팔에 모방학습 정책을 학습시켜 돌리고, 시뮬레이터에서 되던 것이 실물에서 왜 안 되는지를 숫자로 찾습니다.

김광빈, 한성대학교 빅데이터트랙/AI응용학과(2027년 8월 졸업 예정). 지원 분야는 피지컬 AI 가운데 제조 현장 로봇 학습(Sim-to-Real: [용접](#weldbot), [빈피킹](#binpicking), [조립](#plugbot))입니다. 하고 싶은 일은 시범 수집부터 정책 학습, 시뮬레이션, 실물 평가까지 이어지는 로봇 학습 전 과정이고, 단계마다 직접 해 본 것을 [아래](#stages)에 적었습니다. 두 번째 분야는 방산과 감시 AI입니다([센서 변조 탐지](#haegeum), [대드론 감시 비전](https://github.com/gawbi/cuas-vision)).

<br>

## 대표 결과

<div align="center">
<a href="https://github.com/gawbi/plugbot"><img width="100%" alt="왼쪽은 사람 시범으로, 가운데는 시뮬레이터 화면만으로 배운 실물 SO-101이 흔들리는 소켓에 꽂는 장면. 오른쪽은 같은 동작을 Isaac Sim의 UR10e로 옮긴 시각화" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/plugbot-hero.gif" /></a>

<sub>왼쪽과 가운데가 PlugBot의 실물 로봇팔입니다. 왼쪽은 사람 시범으로, 가운데는 시뮬레이터 화면만으로 배운 정책이 흔들리는 소켓에 꽂는 장면입니다. 오른쪽은 같은 동작을 Isaac Sim 안의 실제 크기 UR10e로 옮겨 본 시각화이고, 학습한 정책이 UR10e를 움직인 것은 아닙니다.</sub>
</div>

- **[PlugBot](#plugbot)** ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square)<br>
  값싼 오픈소스 로봇팔 SO-101이 흔들리는 갑판의 소켓에 충전 플러그를 꽂습니다. 사람 시범으로 배운 ACT 정책은 실행 기록 59개 가운데 판정을 남긴 47번을 모두 꽂았고(47/47), 같은 시범을 Isaac Sim에서 다시 그린 화면만으로 배운 정책은 40번 중 39번 꽂았습니다. 4인 팀의 팀장으로 소프트웨어 전체를 맡았고, 해커톤 107팀 중 공동 2위였습니다.<br>
  [요약 영상(72초)](https://youtu.be/O8kFiWqt6co), [저장소](https://github.com/gawbi/plugbot), [웹페이지](https://gawbi.github.io/plugbot/)
- **[카메라 자율주행](#track)** ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square)<br>
  Isaac Sim에서 10번 모두 완주한 주행 모델이 실제 트랙에서는 커브 네 곳에서 전부 벗어났습니다. 그 까닭을 커브 곡률(합성 데이터만 쓴 모델 0.35, 사람 운전 0.60)과 바퀴 회전 효율(실측 0.43)로 재서 찾았고, 반사와 가혹 조건을 넣은 합성 데이터로 다시 학습해 곡률을 0.64까지 올렸습니다. 다만 실제 커브 사진으로 잰 오프라인 값이고, 이 모델만으로 달린 실차 시험은 없습니다. 팀 과제이고 제 몫은 디지털 트윈과 원인 진단입니다.<br>
  [팀 차량의 실차 영상](https://github.com/gawbi/track-digital-twin/releases/tag/real-car-videos), [저장소](https://github.com/gawbi/track-digital-twin)
- **[큐웬 로봇](#hackathon)**<br>
  말로 시키면 규칙 문서를 찾아 읽고 계획을 세워 약통을 옮기는 실물 로봇팔입니다. 팔은 학습된 정책 없이 리더 팔로 기록해 둔 자세 사이를 움직입니다. 계획은 지시문 20개를 세 번 풀어 60건 중 58건이 맞았고, 틀린 2건은 코드 검증에서 걸렸습니다. 계획 단계의 숫자이고 실물 성공률은 재지 못했습니다. 해커톤 400명 중 최종 3위였습니다.<br>
  [요약 영상(67초)](https://youtu.be/wo8Mqb1pdJQ), [저장소](https://github.com/gawbi/qwen-robot)

![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) 실물 로봇 &nbsp; ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) 시뮬레이션 &nbsp; ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square) 데이터셋 평가

2026년 11월과 12월에 대회 여섯 곳에서 상을 받았고, 같은 기간 퓨처렉스 AI연구소 인턴으로 FANUC 빈피킹 셀 시뮬레이션을 만들었습니다. 내역은 [아래](#awards)에, 과제별 정리는 [포트폴리오 사이트](https://gawbi.github.io/lab/)에 있습니다.

<br>

<a name="stages"></a>

## 단계별로 직접 해 본 것

로봇 학습 과제가 시범 수집에서 실물 평가까지 가는 단계마다 직접 해 본 것입니다. 해 보지 않은 단계는 적지 않았습니다.

- **시범 수집과 원격조종**<br>
  SO-101 리더 팔과 팔로워 팔로 꽂기 시범 134개를 녹화했습니다(정지 소켓 94개, 흔들림 갑판 40개). 녹화 화면과 성공 판정 버튼을 만들어 썼고, 작은 리더 팔로 Isaac Sim 안의 UR10e를 움직이는 원격조종도 붙여 봤습니다. [plugbot/act](https://github.com/gawbi/plugbot/tree/main/act)
- **모방학습**<br>
  LeRobot ACT를 실물 시범으로 한 번, 같은 시범을 Isaac Sim에서 다시 그린 화면만으로 한 번 학습시켜 둘 다 실물 팔에서 돌렸습니다. 자율주행에서는 가상 교사 주행과 사람의 키보드 주행을 따라 하는 차선 CNN을 학습했습니다. [PlugBot](#plugbot), [카메라 자율주행](#track)
- **강화학습 (시뮬레이션)**<br>
  Isaac Lab에서 Unitree G1의 평지 보행을 RSL-RL PPO로 학습하고, 보상 항목 하나를 끄는 실험을 했습니다. PPO는 따로 직접 구현해 CartPole로 확인했습니다. [robotics-rl-study](https://github.com/gawbi/robotics-rl-study)
- **시뮬레이션과 디지털 트윈**<br>
  Isaac Sim에 PlugBot 실험을 차린 포토박스(검은 촬영 상자)와 田자 트랙, FANUC 빈피킹 셀을 옮겨 만들고, 조명과 재질, 카메라 위치를 바꿔 가며 학습용 화면을 렌더했습니다. 흔들리는 소켓에 언제 꽂을지는 MuJoCo로 실험했습니다. [plugbot/isaac](https://github.com/gawbi/plugbot/tree/main/isaac), [track-digital-twin](https://github.com/gawbi/track-digital-twin), [rotor-bin-picking](https://github.com/gawbi/rotor-bin-picking)
- **Sim-to-Real 원인 진단**<br>
  트윈으로 배운 팔이 늘 같은 쪽으로 5 mm 빗나가는 것을 보고 가상 카메라가 어긋난 것을 찾았습니다. 시뮬레이터에서 완주하던 차가 실차 커브에서 벗어나는 까닭은 곡률과 바퀴 회전 효율로 쟀습니다. [PlugBot](#plugbot), [카메라 자율주행](#track)
- **평가와 통계**<br>
  성공률에는 Wilson 95% 신뢰구간을 붙였습니다. 실물 두 정책은 Fisher 정확 검정으로, 시뮬레이션은 같은 시드끼리 짝지어 McNemar 검정으로 비교했습니다. 판정 기록이 없는 실행은 성공률 계산에서 뺐습니다. [plugbot/tools/research](https://github.com/gawbi/plugbot/tree/main/tools/research)
- **실물 배포**<br>
  ACT 정책을 실물 SO-101에서 돌렸고, 1 MB짜리 ONNX 차선 모델을 Raspberry Pi 5 실차에 올렸습니다(촬영에서 모터까지 지연 중앙값 34~38 ms). [검증 기록](https://github.com/gawbi/track-digital-twin/blob/main/docs/validation.md)
- **하드웨어 문제 해결**<br>
  팔이 전류를 당길 때마다 USB 허브가 리셋되던 것, 그리퍼 서보가 과부하로 꺼지던 것, 카메라가 몇 시간에 걸쳐 돌아간 것(화면에서 52 px)을 찾아 고쳤습니다. 플러그를 앞으로 내미는 그리퍼 덮개는 CAD로 설계해 출력했습니다. 원인과 해결을 적은 기록이 19건 있습니다. [문제 기록](https://github.com/gawbi/plugbot/blob/main/docs/troubleshooting.md)

<br>

## 과제별 기록

<a name="plugbot"></a>

### PlugBot: 흔들리는 배에 혼자 충전 플러그 꽂기 ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[plugbot](https://github.com/gawbi/plugbot), [웹페이지](https://gawbi.github.io/plugbot/), [요약 영상(72초)](https://youtu.be/O8kFiWqt6co), 4인 팀 Land2Sea 팀장, 소프트웨어 전체 담당

플러그를 소켓에 맞춰 꽂는 삽입 작업(peg-in-hole)을, 대상이 계속 움직이는 조건에서 로봇팔에 학습시킨 과제입니다. 배는 부두에 묶여 있어도 파도 때문에 계속 움직여서, 육상전원 케이블은 아직 사람이 직접 연결합니다. 값싼 오픈소스 로봇팔 SO-101에 사람이 원격조종으로 시범 134개를 보여 ACT 정책을 학습시켰고, 그 가운데 정지 소켓 시범 69개의 관절 값을 Isaac Sim 디지털 트윈에서 다시 재생해 그린 화면만으로도 학습시켰습니다(실물 사진은 한 장도 쓰지 않았습니다). 두 정책 모두 2026년 11월 9~10일 부산에서 오사카로 가는 페리 안에서, 정지 소켓과 모터로 흔드는 갑판에 실물로 시험했습니다. 갑판은 서보 하나로 흔들었고 기본 설정은 진폭 12 mm, 주기 2.5초의 정현파입니다. 실행마다 구동 상태와 설정은 저장하지 않았습니다. 녹화된 앞 카메라 화면에서 2.5초 주기의 갑판 움직임이 보이는 것은 사람 시범 정책의 흔들림 27번 중 18번, 트윈 정책은 기록이 남은 13번 중 1번입니다. 앞 카메라가 갑판과 같이 움직이는 포토박스에 달려 있어 나머지는 화면으로 확인할 수 없습니다. 다만 움직임이 보인 실행과 안 보인 실행이 2\~3분 간격으로 섞여 있어, 나머지에서는 구동이 꺼져 있었을 수도 있습니다.

| 학습 데이터 | 정지 소켓 | 흔들림 갑판 | 합계 | 95% 하한 |
|---|---|---|---|---|
| 사람 원격조종 시범 | 20 / 20 | 27 / 27 | 47 / 47 | 92% |
| Isaac Sim 트윈 화면만 | 20 / 20 | 19 / 20 | 39 / 40 | 87% |

- 사람 시범 정책은 실행 기록이 59개 남아 있고, 판정을 남긴 47번은 전부 꽂았습니다. 나머지 12개는 판정이 없어 세지 않았습니다(7개는 시작하자마자 멈춘 기록, 5개는 끝까지 돌았지만 판정 버튼을 누르지 않은 실행). 이보다 앞서 같은 모델로 정지와 흔들림을 섞어 20번 돌려 19번 꽂은 기록은 팀원 노트북에 합계로만 남아 있어 표에 넣지 않았습니다. 판정은 제가 버튼을 눌러 남겼고 눈가림은 없었습니다. 트윈 정책 40번 가운데 14번(유일한 실패 포함)은 다른 노트북에서 잰 것이라 저장소에는 합계만 있고, 이 노트북의 정지 소켓 13번 가운데 9번은 실행 뒤에 판정을 붙였습니다.
- 표의 하한은 Wilson 95% 신뢰구간의 아래 끝입니다. 47번을 모두 꽂아도 말할 수 있는 것은 성공률 92% 이상이라는 정도이고, 칸별로는 20/20이 84%, 27/27이 88%, 19/20이 76% 이상입니다. 두 정책의 차이는 Fisher 정확 검정에서 p = 0.46이라 이 횟수로는 가리지 못했습니다.
- 트윈으로 배운 모델은 처음에 소켓 오른쪽 아래 약 5 mm에 플러그를 박고 멈췄습니다. 짧게 학습한 체크포인트(5천, 7,500 스텝)는 한 번씩 꽂았는데 1만 스텝부터는 매번 같은 자리였습니다(현장에서 본 것이고 판정 기록은 없습니다). 무작위 실수라면 방향이 늘 같을 리 없어서 가상 카메라를 의심했고, 후보 카메라를 실물 화면 옆에 나란히 렌더해 맞춘 뒤 다시 학습하자 꽂았습니다. 이때 카메라 보정과 학습 길이(1천 스텝)가 같이 바뀌어서, 대회 뒤 학습 길이를 같게 두고 따로 비교했습니다. 보정한 쪽이 시드 3개 모두 사람 시범에 더 가까웠습니다(1초 뒤 핀 끝 오차 40.2 mm 대 45.6 mm, 오프라인). 다만 두 모델 모두 화면 대신 회색 이미지를 넣었을 때 오차가 더 작아서(37.8 mm, 35.0 mm) 이 지표로 실물 성패까지 가릴 수는 없고, 보정의 효과를 실물로 확인하는 일이 남아 있습니다.
- 꽂는 시점은 MuJoCo에서 따로 실험했습니다. 0.3초 뒤 소켓 위치를 예측해 꽂으면 6 cm 파도에서 88%, 지금 보이는 위치를 따라가면 46%였습니다(같은 파도 100번). 그런데 실물 ACT처럼 3.3초 분량의 동작을 관측 없이 실행하는 형태로 제어기를 다시 짜면, 0.02초마다 다시 계획할 때 90%와 47%이던 것이 35%와 25%로 떨어졌습니다(각본 제어기로 잰 값이고 ACT로 잰 값은 아닙니다). 간격을 1초로 줄이는 것만으로는 성공률이 오르지 않았고, 예측의 성공률이 3.3초 때를 뚜렷이 넘은 것은 0.33초 이하부터였습니다. 파도가 크면 예측만 붙여서는 부족하고, 묶음을 실행하는 도중에도 반응하게 해야 한다고 봅니다. 같은 실험을 Isaac Sim 물리로 옮기면 따라가기도 30번을 모두 꽂아 차이가 재현되지 않았고, 원인은 아직 모릅니다. 이 예측 제어기는 실물 정책에 붙이지 않았습니다.

<div align="center">
<a href="https://github.com/gawbi/plugbot"><img width="100%" alt="꽂힌 자세에서 본 실물 카메라 화면과 Isaac Sim 트윈 화면 비교" src="https://raw.githubusercontent.com/gawbi/plugbot/main/outputs/twin_vs_real.png" /></a>
</div>

<br>

<a name="track"></a>

### 카메라 자율주행 Sim-to-Real ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square)

[track-digital-twin](https://github.com/gawbi/track-digital-twin), [팀 차량의 실차 영상](https://github.com/gawbi/track-digital-twin/releases/tag/real-car-videos), 팀 과제, 광운대학교 매치업 심화과정 경진대회 포스터 부문 최우수상, 실무보고서 부문 우수상

팀 과제 중 제가 맡은 부분은 Isaac Sim 디지털 트윈과 Sim-to-Real 진단입니다. 과제는 Raspberry Pi 5 차량이 카메라 한 대로 田자 트랙을 달리며 표지를 읽고 출발점으로 돌아오는 것이고, 최종 차량 소프트웨어와 12월 4일 시연 기록은 팀원 저장소 [AutoMobile](https://github.com/Edwin29/AutoMobile)에 있습니다.
트랙을 Isaac Sim에 옮겨 놓고 카메라 영상만 보고 운전하는 CNN을 학습했는데, 시뮬레이터에서는 10번 모두 완주한 모델이 실제 트랙에서는 커브 4곳에서 전부 벗어났습니다. 그 차이를 하나씩 찾았습니다.

- 합성 데이터만으로 배운 모델은 바깥 커브 네 곳에서 모두 곧장 나갔습니다. 실제 주행 데이터로 배운 두 모델은 큰길 커브를 돌았지만 조명이 매트에 비치는 구간과 좁은 도로에서 벗어났습니다. 합성 모델에 반사, 밝기, 모터 차이를 넣으면 시뮬레이터에서도 5번 모두 1 m 안에서 이탈했습니다.
- 시뮬레이터(PhysX)의 바퀴는 전진하면서 꺾을 때 명령한 회전의 3~9%만 냈습니다(제자리 회전은 약 40%). 실차에서 잰 회전 효율(0.43)을 넣은 운동학 스키드 모델로 바꿨습니다.
- 처음에는 회전 값만 보고 "세 모델 모두 사람의 절반만 꺾는다"고 판단했다가, 차가 그리는 곡률(회전 ÷ 전진)로 다시 보고 바로잡았습니다. 덜 꺾는 건 합성 데이터만 쓴 모델 하나였고(0.35, 사람 운전 0.60), 반사와 가혹 조건을 넣은 합성 데이터로 다시 학습하자(A5b) 0.64가 됐습니다. 실제 커브 사진 581장으로 잰 오프라인 값입니다. 반사, 밝기, 모터 차이를 한꺼번에 넣은 가혹 조건은 아직 5번 모두 실패합니다.
- 최종 시연 차량은 팀원이 A5b 가중치에서 출발해 자체 시뮬레이터에서 DAgger로 다시 학습한 모델로 달렸고, A5b는 그 최종 비교의 [기준 모델](https://github.com/Edwin29/AutoMobile/blob/main/lab/cnn_finetune/results/DAGGER_REPORT.md)로 쓰였습니다. A5b를 차선 모델로 넣은 실차 기록은 67개입니다(11월 14일부터 12월 1일). 48개는 사람이 중간에 멈췄고 5개가 출발점 복귀로 끝났습니다. 나머지 14개는 바퀴를 돌리지 않은 시험 3개, 오류로 끝난 3개, 종료 사유가 남지 않은 8개입니다. 지도 정합과 교차로 판단을 함께 쓴 주행이라 CNN만의 성적은 아니고, A5b만으로 달린 실차 시험은 없습니다.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-light.svg" />
  <img width="100%" alt="실제 커브 사진에서 모델이 그리는 곡률: 합성 데이터만 0.35, 반사, 가혹 합성 0.64, 실제 데이터만 0.78, 사람 운전 0.60" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/track-curvature-dark.svg" />
</picture>
</div>

<br>

<a name="weldbot"></a>

### 레이저 가상용접 팔 (IRC 2026 매니퓰레이터) ![REAL](https://img.shields.io/badge/REAL-F0883E?style=flat-square) ![DATASET](https://img.shields.io/badge/DATASET-A371F7?style=flat-square)

[irc2026-weldbot](https://github.com/gawbi/irc2026-weldbot), [트러블슈팅 기록](https://gawbi.github.io/irc2026-troubleshooting/), [요약 영상(69초)](https://youtu.be/ggvddb2XSjA), 팀 뉴트로 아크, 본선 진출

사람이 리더 팔로 용접 동작을 시연하면 ACT가 따라 배우고, SO-102 팔이 레이저 포인터로 용접선을 따라갑니다. 실제 아크 용접은 하지 않습니다. 원본은 팀 저장소(donghee-ai/irc2026)라 커밋 대부분이 팀원 계정입니다. 텔레옵 시연 수집과 실물 실행과 분석은 팀원이 맡았고, 제가 맡은 부분은 팔 끝의 레이저 홀더 설계와, 화면이 조금만 달라져도 출력이 흔들리는 ACT를 덜 흔들리게 하는 영상 변형 학습이었습니다.

- 레이저 토치 홀더의 첫 출력 세트 7개(SO-101 체결 베이스, 축소 토치 모양의 레이저 홀더 일체형, 서보 레버와 집게 혼 결합부, 레이저 지름 확인 게이지 등)와 v3 초안을 STL로 설계했습니다([hardware/before_laser](https://github.com/gawbi/irc2026-weldbot/tree/main/hardware/before_laser), 제 계정 커밋). 출력해 보니 모터가 용접판에 부딪혀서, 팀원과 아이디어를 나누며 다시 설계한 것이 대회에 쓴 최종 엔드이펙터입니다.
- 팀원이 실물로 48번 돌린 기록에서 같은 모델이 오전에는 되고 저녁에는 대부분 실패했습니다. 팀원의 분석으로는 출력 차이의 대부분(10.0° 중 8.4°)이 손목 카메라 화면에서 나왔지만 밝기와 색을 맞춰도 0.6°만 바뀌어, 밝기 탓은 아니었습니다. 그날 시연판을 분해했다 다시 조립했기 때문에 판이나 지그가 덜 고정됐을 가능성을 의심하고 있고, 틀어진 방향과 크기는 아직 재지 못했습니다.
- 원인을 다 찾지 못한 채, 오프라인에서는 밝기 +20%나 흐림만으로도 오차가 1.5\~1.7배로 커지는 것을 보고 영상 변화 전반에 덜 민감하게 만들기로 했습니다. PC에서 카메라 영상과 시연 에피소드에 밝기, 흐림, 잡음 같은 변형을 넣어 다시 학습했고, 판 자리별로 떼어 둔 검증 시연으로 잰 오프라인 스트레스 시험(16개 조건)에서 가장 나쁜 배율이 ×1.02\~1.05로, 기존 모델들의 ×1.07\~1.68보다 낮았습니다. 기존 모델은 오래 학습할수록 배율이 커졌습니다([docs/ROBUSTNESS.md](https://github.com/gawbi/irc2026-weldbot/blob/main/docs/ROBUSTNESS.md)). 다만 기존 모델은 학습에 쓴 시연으로 잰 값이라 조건이 완전히 같지는 않고, 실물에서 좋아지는지는 아직 비교하지 못했습니다.
- 다음 계획: 리더 팔 시연은 사람 팔과 관절 구성이 달라 고르지 않았습니다(같은 판 자리에서도 손목 굽힘이 45°까지 차이). 그래서 용접도 자율주행 과제처럼 Isaac Sim 합성 데이터와 도메인 랜덤화, DAgger로 학습해 보려 합니다.

용접은 시뮬레이션으로도 다뤘습니다. [weldsim](https://github.com/gawbi/weldsim)은 포스코이앤씨 산학과제를 하면서 만든 것으로, 용접 협동로봇 뉴로메카 OPTi3를 이동 베이스 네 가지(고정 레일, 바퀴형, 사족보행, 스파이더)에 올려 같은 용접 작업 흐름을 돌립니다. Isaac Sim 물리로 잰 경로 오차는 구성에 따라 0.10\~0.36 mm였습니다(허용 1 mm). 사족보행 로봇의 걷기 정책은 Isaac Lab으로 직접 학습했고, 용접선 보정 정책은 같은 과제의 팀 저장소 것을 가져다 썼습니다. UR5e 직선 경로 추종과 리더 팔 원격조종 실습은 [ur5e-welding-lab](https://github.com/gawbi/ur5e-welding-lab)에 있습니다. 둘 다 실물 로봇은 없습니다.

<br>

<a name="binpicking"></a>

### 빈피킹 셀 시뮬레이션 (인턴 과제) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[rotor-bin-picking](https://github.com/gawbi/rotor-bin-picking), [lite6-bin-picking](https://github.com/gawbi/lite6-bin-picking)

상자에 층층이 쌓인 로터를 FANUC M-20iD/25가 손목 카메라로 찾아 집어 옮기는 셀을 Isaac Sim 6.2로 만들었습니다. 모두 시뮬레이션이라 실물로 검증하지 않았고, 카메라 잡음의 숫자는 사양서와 구조광 원리에서 온 가정입니다. 깊이 영상 한 장에서 학습 없이 CAD 윗면 모양에 맞춰 로터의 6D 자세를 찾고, 한 단을 다 비우면 그리퍼를 바꿔 달아 빈 상자를 옮겨 쌓습니다. 상자마다 로터를 4개씩 넣고 상자를 3단, 6단, 9단으로 쌓아 비운 시뮬레이션에서 집기 시도 71번, 142번, 214번이 모두 성공했습니다.
Lite6 쪽은 받은 빈피킹 시뮬레이션을 Isaac Sim 6.2로 옮겨 MoveIt 2와 연결한 것입니다. 목표 자세 두 개에서 MoveIt 실행 결과의 TCP 오차가 0.40 mm와 0.60 mm였고, 실물 로봇과는 연결하지 않았습니다.

<br>

### 휴머노이드 보행 강화학습 ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[robotics-rl-study](https://github.com/gawbi/robotics-rl-study)

PPO는 PyTorch로 직접 구현해 CartPole로 확인했고, Unitree G1의 평지 보행은 Isaac Lab에서 RSL-RL PPO로 학습했습니다(4,096개 환경, 1,500 iteration, 약 27분).
발을 들어 올리는 보상(`feet_air_time`) 하나만 끄고 다시 학습해 보니, 넘어지는 비율과 명령 추종은 거의 같았고 발 미끄러짐 벌점만 32% 커졌습니다.
시드 하나로 본 결과라 아직 확정하지 않았습니다.

<div align="center">
<a href="https://github.com/gawbi/robotics-rl-study/blob/main/day5-g1-reward-experiment/notes.md"><img width="100%" alt="왼쪽은 기본 보상, 오른쪽은 feet_air_time을 끈 정책" src="https://raw.githubusercontent.com/gawbi/robotics-rl-study/main/day5-g1-reward-experiment/images/exp0_vs_exp1.gif" /></a>
</div>

<br>

<a name="hackathon"></a>

### 12월 해커톤 수상작

- **[큐웬 로봇](https://github.com/gawbi/qwen-robot)** (Build with Qwen: AutoRAG Hackathon 아이디어 트랙 우수상): "나 할머니야, 아침약 줘"라고 말하면 사람과 시간대에 맞는 약통을 꺼내 그 사람의 바구니에 넣는 돌봄 로봇팔입니다. 누가 언제 어떤 약통을 받는지는 로봇이 학습한 것이 아니라 규칙 문서에 적혀 있어서, 문서 한 줄을 고치면 재학습 없이 행동이 바뀝니다. 검색으로 찾은 문서만 넣는 이 방식에서 지시문 20개를 세 번 풀어 60건 중 58건의 계획이 맞았고, 틀린 2건은 코드 검증에서 걸렸습니다. 비교하려고 잰 문서 전체 방식의 오답 6건까지 합쳐, 약통을 잘못 옮기려 한 계획 8건이 모두 검증을 통과하지 못했습니다. 계획 단계의 결과이고 실물 성공률은 재지 않았습니다. 팔은 학습된 정책 없이 리더 팔로 기록해 둔 자세 사이를 움직입니다. 로봇 없이 모의 모드로 도는 테스트 90개를 CI가 돌립니다. [시연 영상](https://www.youtube.com/watch?v=lP3iSZy_QkQ), [요약 영상(67초)](https://youtu.be/wo8Mqb1pdJQ)
- **[Factory HUD](https://github.com/gawbi/rokid-factory-voice)** (Physical AI Hackathon Korea 2위, 최대 4인 팀전에 1인 출전): Rokid 안경 음성으로 Agora 대화형 AI, MCP, ROS 2를 거쳐 Isaac Sim 가상 공장 로봇을 움직이는 관제 데모입니다. 대회장에서 빌린 실제 안경으로 한국어와 영어 지시(이동, 정지, 주문)를 처리했고, 불이 나면 사람이 승인한 뒤에만 소방 로봇이 출동하게 했습니다. 따로 잰 응답 시간은 말끝부터 응답 시작까지 보통 약 3.0초였고(끝까지 재생된 13회), 가장 느린 구간은 음성합성이었습니다. [시연 영상](https://www.youtube.com/watch?v=1l-4XGiMBTY), [요약 영상(72초)](https://youtu.be/sJFBdUTT2vU)
- **[WABBIT](https://github.com/gawbi/dreamrobot)** (Ralphthon Physical Track 1 3위, 3인 팀): 주문한 물건을 집어 상자에 담는 로봇팔입니다. 대회 당일 실물 팔(reBot B601-RS)로 인형을 집어 상자에 넣는 데 두 번 성공했습니다. 이 두 번은 단계마다 카메라 사진을 보고 코딩 에이전트(Codex)가 다음 목표를 정하는 방식이었고, 집은 물건이 맞는지 확인하는 단계는 실물로 돌리지 못했습니다. [요약 영상(72초)](https://youtu.be/Ler8Z9e_vRE)
- **[로보캐스트](https://github.com/gawbi/robocast)** (차세대통신 x 융합 창업 아이디어 경진대회 AWS 특별상, 팀장): 기지국이 0.3~1초 뒤의 지연과 끊김을 예보해 로봇이 미리 대비하게 하자는 아이디어를 시뮬레이션으로 따져 봤습니다. 2초 끊김에서 로봇 안의 작은 AI를 깨우는 데 1.5초가 걸린다고 가정하면 예보가 있을 때 성공률이 76.9%에서 98.2%로 올랐지만(조건당 3,072회), 이 조건은 결과를 본 뒤에 더한 것이고 미리 정해 둔 0.5초 조건에서는 차이가 없었습니다. 예보 모델은 만들지 않고 정확도를 가정했으며, 실제 로봇과 통신망에서는 재지 않았습니다. [요약 영상(72초)](https://youtu.be/i_Rzb7Ia3CI)

<br>

### 말하고 걷는 상상부기 (캡스톤 준비) ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

<img align="right" width="200" alt="상상부기 로봇 MuJoCo 시뮬레이션: 무게중심 확인, 후드티 비교, 원본 보행 정책으로 걷기" src="https://raw.githubusercontent.com/gawbi/gawbi/main/assets/bugi-sim.gif" />

한성대 마스코트 상상부기 모양의 이족보행 로봇입니다. [Open Duck Mini v2](https://github.com/apirrone/Open_Duck_Mini)의 다리를 그대로 쓰고, 실물을 만들기 전에 MuJoCo로 외형부터 맞춰 봤습니다.
동상 비율대로 만들면 무게중심이 발 뒤로 가서 서지 못했고, 몸통과 머리를 앞으로 옮기고 배터리를 배 쪽으로 내려서 해결했습니다. 원본 보행 정책을 부기 무게 모델에 그대로 돌려 13초 동안 86cm를 걸었습니다.
실물 제작과 부기용 정책 학습은 다음 학기에 합니다. 학교 캐릭터를 쓰는 프로젝트라 저장소는 비공개입니다(캐릭터, 로고 © 한성대학교).

<br clear="right">

<br>

<a name="haegeum"></a>

### UAV, UGV 센서 변조 탐지 ![SIM](https://img.shields.io/badge/SIM-58A6FF?style=flat-square)

[haegeum-addon](https://github.com/gawbi/haegeum-addon), 두 번째 분야(방산), DAH 2026 국방 AI 해커톤, 팀 해금의 방어 모듈과 공격 시뮬레이션 부분

UAV, UGV 센서가 조작됐는지 VAE 재구성 오차로 잡는 ROS2 모듈입니다. 공격을 만드는 에이전트(Red Agent)를 따로 짜서 검증했고, 추론은 [CPU 스레드 1개, batch=1](https://github.com/gawbi/haegeum-addon/blob/main/benchmarks/README.md)에서 p99 0.119ms(UAV), 0.041ms(UGV)였습니다.

<details>
<summary>검증하면서 찾은 한계와 정정한 것 3가지</summary>
<br>

- UAV 모델에 학습에 없던 공격을 넣어 보니 GPS 동결과 재전송은 GPS와 IMU의 잔차로 모두 잡았지만, 전체 센서 동결은 하나도 못 잡았습니다(Recall 0). 20행이 똑같으면 복원이 가장 쉬워 점수가 정상보다 낮아지는, 단방향 임계값 규칙의 사각지대입니다.
- MuJoCo에서 UGV를 몰며 GPS 위치를 속여 보니 기존 피처 10개로는 거의 못 잡았고, GPS 위치와 휠 오도메트리의 잔차 2개를 더하자 드리프트와 동결은 모두 잡혔습니다. 고정 편향 4 m는 Recall 0.73에 그쳤고, 평지와 시드 하나 조건입니다.
- 예전에 보고하던 Recall 0.714는 모델이 놓친 것이 아니라, 공격이 들어가지 않은 윈도우까지 양성으로 센 라벨 탓이었습니다(미탐 707건 중 693건). 처음 적은 원인 설명이 틀려서 정정한 평가를 따로 적었습니다. 모두 합성 데이터와 시뮬레이션이라 실제 기체에서 같은 숫자가 나온다고는 말하지 않습니다.

</details>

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

**[Isaac Sim 가상 공장 라인](https://github.com/gawbi/fanuc-factory-line)**
FANUC 로봇으로 가공, 용접, 빈피킹, 출하까지 이어지는 가상 공장 라인입니다. 시뮬레이션이고 실물 로봇은 없습니다. 용접 로봇을 이동 베이스에 올린 [weldsim](https://github.com/gawbi/weldsim)은 [용접 절](#weldbot) 끝에 적었습니다.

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

<a name="awards"></a>

## 수상과 경력

- 2026.11 동남권 멀티도메인 모빌리티 비즈니스 해커톤 **본선 우수상**(부산테크노파크원장상, 107팀 중 공동 2위), [PlugBot](#plugbot), 4인 팀 팀장
- 2026.12 광운대학교 매치업 심화과정 경진대회(주최 교육부, 국가평생교육진흥원) **포스터 부문 최우수상, 실무보고서 부문 우수상**, [카메라 자율주행](#track), 팀 과제, [수상 사진](https://github.com/gawbi/gawbi/blob/main/assets/matchup-award.jpg)
- 2026.12 [Physical AI Hackathon Korea](https://luma.com/wjdcuwk4) (Agora × Rokid) **2위**, 최대 4인 팀전에 1인 출전, [Factory HUD](#hackathon)
- 2026.12 Build with Qwen: AutoRAG Hackathon 아이디어 트랙 **우수상**(400명 중 최종 3위), [큐웬 로봇](#hackathon)
- 2026.12 [Ralphthon Physical](https://ralphthon.org/physical/t/61f165768082) (Team Attention) Track 1 (Codex × Robot Arm) **3위**, [WABBIT](#hackathon), 3인 팀
- 2026.12 차세대통신 x 융합 창업 아이디어 경진대회 **AWS 특별상**(66개교 131팀 참가), [로보캐스트](#hackathon), 4인 팀 도플러 팀장
- 2026.11\~12 **인턴** 퓨처렉스 AI연구소(6주), 화낙(FANUC) 로봇 빈피킹을 목표로, 카메라로 잰 부품 위치를 Isaac Sim에 옮겨 집기 시뮬레이션(실물 로봇 연동 전). [빈피킹 셀 시뮬레이션](#binpicking)

<br>

## 일하는 방식

AI 네이티브 인재가 로봇으로 현장 문제를 풉니다. 시간의 한계는 AI로 돌파하고, 기술의 한계는 직접 들이받아 뚫어냅니다.

- 코드는 AI 코딩 에이전트와 같이 짭니다. 무엇을 만들지, 실험을 어떻게 할지, 무엇을 성공으로 칠지는 제가 정하고 하드웨어 디버깅도 직접 합니다. PlugBot은 이렇게 해서 실물 학습, 디지털 트윈, 시뮬레이션 연구, 큰 팔 원격조종 시각화까지 11일 동안 만들었습니다.
- '로컬 미니멈(Local Minimum)에 빠진 건 아닌지', '보상 해킹(Reward Hacking)이 발생한 건 아닌지' AI의 결과물을 누구보다 날카롭게 의심합니다. 에이전트가 내놓은 숫자와 해석은 기록 파일과 대조해 틀린 것을 버립니다. 예를 들어 "Isaac Sim에서 따라가기가 100%인 건 충돌을 실패로 세지 않아서"라는 설명은, 충돌을 실패로 세도 100%가 나와서 버렸습니다.
- 숫자마다 실물인지 시뮬레이션인지, 몇 번 해서 나온 값인지, 어디까지 확인했는지를 같이 적습니다. 기록에 없는 시도는 세지 않습니다.
- 처음 판단이 틀렸으면 고친 기록을 남깁니다. 자율주행의 "세 모델 모두 절반만 꺾는다"와 센서 변조 탐지의 Recall 0.714가 그렇게 정정한 것입니다.
- 결과는 다시 돌려 볼 수 있게 둡니다. PlugBot의 MuJoCo 결과표와 큐웬 로봇의 테스트 90개는 푸시할 때마다 CI가 다시 돌립니다.

<br>

## 아직 못 한 것

- PlugBot의 실물 시험은 배 위에 올린 모형 흔들림 갑판에서 했고 실제 선박 소켓이 아닙니다. 조건마다 20~27번이라 성공률의 아래쪽 한계를 보여 줄 뿐 신뢰성을 증명하지는 못합니다. 갑판의 구동 상태를 실행마다 남기지 않아, 갑판이 움직인 것이 화면으로 확인되는 실행은 사람 시범 정책 18번과 트윈 정책 1번입니다. 대회 뒤에는 손목 카메라 선이 망가져 새 실물 측정이 없습니다.
- 소켓 움직임 예측은 MuJoCo에서만 효과를 봤고 Isaac Sim에서는 재현되지 않았습니다. 실물 정책에는 붙이지 않았습니다.
- 실물로 다룬 팔은 SO-101과 reBot 같은 작은 팔입니다. FANUC, UR, Lite6는 여기 적은 범위에서 모두 시뮬레이션입니다.
- 자율주행에서 반사와 가혹 조건을 넣어 다시 학습한 모델(A5b)만으로 달린 실차 시험은 없고, 시뮬레이터의 가혹 조건 전체는 아직 통과하지 못합니다.
- 용접 팔의 영상 변형 재학습은 오프라인 검증까지 했고, 실물에서 좋아지는지는 비교하지 못했습니다.
- 큐웬 로봇과 WABBIT은 실물 성공률을 말할 만큼 반복하지 못했습니다.

<br>

## 사용하는 도구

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
