---
layout: post
title: "Co-folding은 지금 어디까지 왔나 — PXR 블라인드 챌린지 참가 기록"
date: 2026-11-30 05:00:00
lang: ko
permalink: /ko/blog/2026/pxr-blind-challenge/
alt_url: /blog/2026/pxr-blind-challenge/
description: OpenADMET PXR 블라인드 챌린지에 공개 co-folding 모델 네 개로 참가했습니다. 재학습 없이 Tier 1 — 1위와 통계적으로 구분되지 않는 그룹에 들었습니다.
tags: ["co-folding", "구조예측"]
categories: ["챌린지"]
thumbnail: assets/img/post-pxr-oa-engagement.png
toc:
  sidebar: right
  collapse: expanded
---

2026년 3월부터 7월까지 OpenADMET이 사람 PXR(pregnane X receptor)을 대상으로 블라인드
챌린지를 열었습니다. 구조 트랙에 약 100팀이 참가했습니다. 우리는 NamuICT로 참가해
**Tier 1** 에 들었습니다. 1위와 통계적으로 구분되지 않는 그룹입니다.

**아무것도 학습시키지 않았습니다.** 쓴 모델은 전부 공개된 것이고 추론만 돌렸습니다.
우리가 설계한 건 모델 바깥쪽 — 구조를 몇 개 만들지, 그중 무엇을 고를지입니다.

## 챌린지

| | |
|---|---|
| 이름 | OpenADMET PXR Blind Challenge |
| 기간 | 2026년 3월 17일 ~ 7월 1일 |
| 구조 트랙 | 약 100팀 |
| 테스트셋 | 신규 X-ray 결정구조 184개 |
| 주 지표 | LDDT-PLI |
| 보조 지표 | BiSyRMSD |
{: .table-plain}

정답은 마감까지 공개되지 않았습니다. 리간드마다 pose 하나씩 제출했고, 주최측이 채점할
때까지 아무것도 볼 수 없었습니다.

## PXR이 왜 어려운가

PXR은 몸에 들어온 외래 물질을 감지하는 수용체입니다. 서로 닮지 않은 화합물을 폭넓게 받아들이는 게 역할이고,
그래서 리간드 결합 포켓이 크고 유연합니다. 구조 예측에는 두 가지가 따라옵니다.

**참조 구조 하나를 템플릿으로 쓰면 잘 안 됩니다.** 어떤 리간드에 맞는 포켓 모양이
다음 리간드에는 안 맞습니다. 결정구조 하나에 도킹하면 그 구조의 유도적합(induced fit)을 그대로
물려받습니다.

**그리고 모델의 신뢰도가 하필 중요한 경우에 믿을 게 못 됩니다.** 포켓이 여러 모양을
가질 수 있으면, 모델이 확신하는 모양이 정작 이 리간드가 고른 모양이 아닐 수 있습니다.

리간드가 유연할수록 치르는 대가는 주최측의 사후 분석에도 나옵니다. 우리 제출물만이 아니라
전체 참가자에 걸친 결과입니다.

{% include figure.liquid loading="eager" path="assets/img/post-pxr-oa-lddt-flexibility.png" class="img-fluid" alt="전체 참가자 기준, 리간드 회전가능결합 수와 작용기 유무에 따른 화합물별 LDDT-PLI" %}
<div class="caption">OpenADMET, <em>Fantastic Poses and Can We Even Find Them?</em> (2026),
Figure 3 [2]. CC BY 4.0. 화합물별 LDDT-PLI 중앙값은 회전가능결합 1개에서 약 0.80,
10개에서 약 0.39 로 떨어집니다.</div>

## 무엇을 만들었나

공개 co-folding 모델 네 개, 추론만:

| 모델 | 설정 |
|---|---|
| AlphaFold3 | A50 + B5 + C5 + D5 템플릿 조합 |
| Boltz-2 | A50 + B5 + C5 + D5 템플릿 조합 |
| Chai-1 | 기본값 |
| ESMFold2 | 기본값 |

리간드당 **중앙값 155개** pose(범위 139~212), 184개 리간드에 걸쳐 **총 31,779개 후보**가
나왔습니다.

**모델을 더한다고 저절로 좋아지지는 않습니다.** LDDT-PLI 기준입니다.

| 구성 | LDDT-PLI |
|---|---:|
| Chai-1 단독 | 0.415 |
| Boltz-2 단독 | 0.455 |
| ESMFold2 단독 | 0.490 |
| AlphaFold3 단독 | **0.502** |
| 3모델 | 0.499 |
| **4모델** | **0.512** |

3모델은 AlphaFold3 단독을 **못 넘었습니다.** 네 번째 모델이 들어가고서야 단일 최고를
넘어섰습니다. ESMFold2는 42개 리간드에서 선택됐는데, 그 42개에서 ESMFold2가 0.577,
AlphaFold3가 0.530이었습니다. 가장 강한 모델이 놓친 경우를 건져냈습니다.

최종 선택은 네 모델에 고르게 퍼졌습니다 — Chai-1 51, AlphaFold3 46, Boltz-2 45,
ESMFold2 42. 어느 하나가 독식하지 않았습니다.

## pose 하나를 어떻게 골랐나

리간드당 후보가 155개고 정답은 없습니다. 선별이 문제의 전부입니다.

**z-hybrid** 라고 부르는 방식을 썼습니다.

1. 모델별로, 그 모델이 가장 확신한 pose를 고른다
2. 각 모델의 신뢰도를 z-score로 바꿔 네 모델을 같은 잣대에 올린다
3. z-score가 가장 높은 모델의 pose를 제출한다

**두 번째 단계가 핵심입니다.** 신뢰도 원값은 모델끼리 비교할 수 없습니다. 분포가 제각각이기
때문입니다. 모델별로 먼저 정규화하면 *"이 모델은 원래 숫자가 높게 나온다"* 에 가려져 있던
*"이 모델이 이 리간드에 유난히 확신한다"* 가 드러납니다.

여기에 더해, 신뢰도가 낮은 꼬리 쪽 리간드 8개는 Protenix로 별도 rescue를 돌렸습니다.

## 결과

공식 리더보드입니다.

| | |
|---|---|
| LDDT-PLI | **0.5125 ± 0.0197** |
| BiSyRMSD | **3.8639 ± 0.2025** |
| 순위 | 7 |
| 등급 | **Tier 1** |
{: .table-plain}

공식 구조 리더보드의 Tier 1 전체입니다 [1].

| 순위 | 팀 | 등급 | LDDT-PLI | BiSyRMSD |
|---:|---|---|---:|---:|
| 1 | willvith | Tier 1 | 0.5302 ± 0.0184 | 3.6476 ± 0.1735 |
| 2 | e-phy | Tier 1 | 0.5241 ± 0.0185 | 3.6936 ± 0.1714 |
| 3 | Radi | Tier 1 | 0.5226 ± 0.0191 | 3.7524 ± 0.1835 |
| 4 | bear | Tier 1 | 0.5179 ± 0.0180 | 3.7448 ± 0.1720 |
| 5 | xX-its-amit-Xx | Tier 1 | 0.5173 ± 0.0187 | 3.8006 ± 0.1919 |
| 6 | mittface | Tier 1 | 0.5159 ± 0.0187 | 3.8178 ± 0.1925 |
| **7** | **NamuICT** | **Tier 1** | **0.5125 ± 0.0197** | **3.8639 ± 0.2025** |
| 8 | TangerineTrees | Tier 1 | 0.5124 ± 0.0179 | 3.8245 ± 0.1722 |
| 9 | dargason | Tier 1 | 0.5118 ± 0.0176 | 3.8574 ± 0.1874 |
| 10 | ver228 | Tier 1 | 0.5114 ± 0.0183 | 3.8831 ± 0.1929 |
| 11 | dnan-ipd | Tier 2 | 0.5050 ± 0.0185 | 3.9038 ± 0.1804 |

11위부터 Tier 2입니다. Tier 1 전체의 LDDT-PLI 폭은 **0.0188** 이고, 표의 모든 오차범위가
이웃과 겹칩니다.

### Tier 1이 무슨 뜻인가

주최측은 점수만으로 줄 세우지 않았습니다. 점수를 bootstrap으로 재표집해서 **항목 간
차이가 통계적으로 실재하는지 검정**한 뒤 등급을 나눴습니다. 주최측 표현입니다.

> The top tier contains all continuous entries that were not found to be statistically
> distinct from the top entry, with the second tier starting at the first entry that was
> found to be statistically distinct.

Tier 1에는 **10개 제출물**이 들어갔습니다. 그 안에서 7위라는 건 점수 순서상의 자리일 뿐,
측정된 격차가 아닙니다. **주최측 검정으로는 1위와 구분되지 않습니다.**

이 글이 말하려는 건 이겁니다 — **재학습 없이 공개 모델만 묶어서 최상위 등급에 들었습니다.**

## 숫자가 함께 말하는 것

LDDT-PLI가 아니라 pose 정확도로 보면, 제출한 top-1 pose가 결정구조와 2 Å 이내였던 건
**184개 중 56개(30.4%)** 입니다. RMSD 중앙값은 3.73 Å입니다.

**Tier 1과 30.4%는 둘 다 사실이고, 그 사이의 간극이 흥미로운 지점입니다.**

맞는 pose가 어디서 사라졌는지 따라가 보면,

```
111  후보 풀 어딘가에 맞는 pose가 있던 리간드
 74  모델별 선별 단계를 통과
 56  모델 간 선별 단계를 통과
```

건질 수 있었던 경우의 **절반 이상을 생성이 아니라 선별에서 잃었습니다.** 더 들어가면,
실패한 128개 중 **77개(60.2%)** 는 맞는 내부 구조가 풀에 들어 있었는데 제출하지 않은
경우였습니다.

**답을 갖고 있었는데 고르지 못했습니다.**

이건 "모델이 부족하다" 와는 다른 문제고, 해법도 다릅니다. 챌린지 이후 몇 달 동안 그
해법을 찾아봤습니다. 다음 글에서 무엇을 시도했고 어떻게 됐는지 다룹니다.

---

## References

[1] OpenADMET. *It's the End of the PXR Challenge as We Know It (and I Feel Fine).* 2026년 7월 3일. doi:[10.5281/zenodo.21786098](https://doi.org/10.5281/zenodo.21786098)

[2] OpenADMET. *Fantastic Poses and Can We Even Find Them? What We Learned About PXR
Structure Prediction in Our Recent Challenge.* 2026년 10월 16일.
doi:[10.5281/zenodo.23408091](https://doi.org/10.5281/zenodo.23408091)

이 글의 카드 이미지는 [1]의 커뮤니티 참여 추이 그림이다. CC BY 4.0.

제출물: [github.com/chrisgyusik/PXR_challenge](https://github.com/chrisgyusik/PXR_challenge)
