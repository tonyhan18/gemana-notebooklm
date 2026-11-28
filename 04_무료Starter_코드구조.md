# 무료 Starter 코드 구조

출처
- 안내글: https://blog.naver.com/zacra/224382618923
- 신청 폼: https://forms.gle/u3Vino5ctxD9cXRQ9
- 카페: https://cafe.naver.com/pythonautogma
- 포털: https://gma.zacra007.workers.dev

---

## 1. 무엇인가

"투자전략 → 백테스트 → 실제 자동매매"의 전체 흐름을 경험할 수 있게 무료 공개한 코드.
유료 패키지의 축소판이며, **한국투자증권(KIS) 국내주식 전용**이다.

## 2. 파일 구성

| 파일 | 역할 |
|---|---|
| `KIS_Common.py` | yaml 설정 로드, 앱키/시크릿/계좌 조회, **토큰 발급·파일 캐시**, 모드 전환(REAL/VIRTUAL), 날짜 유틸, 일봉 조회(FinanceDataReader) |
| `KIS_API_Helper_KR.py` | 잔고(GetBalance), 보유종목(GetMyStockList), 현재가(GetCurrentPrice), 종목명(GetStockName), **시장가 매수/매도**(MakeBuyMarketOrder / MakeSellMarketOrder) |
| `KIS_KR_Test.py` | 연동 점검 예제 (잔고 → 보유 → 현재가 → 일봉). 주문부는 주석 처리 |
| `Static_Asset_Allocation_Test.py` | 고정비중 포트폴리오 백테스트 (CAGR/MDD/누적수익률/낙폭 차트) |
| `Static_Asset_Allocation_Efficient_Frontier.py` | 효율적 투자선 + 자동분산 샤프 최대화 → 추천 비중 산출 |
| `Static_Asset_Allocation_Bot_KR.py` | 실주문 봇 (잔고 → 목표비중 갭 계산 → 매도/매수) |
| `myKIS_StockInfo.yaml` | 자격증명 설정 파일 |

## 3. 필수 패키지

```
pip install pyyaml requests pytz pandas matplotlib numpy scipy finance-datareader
```

## 4. API 범위 (중요)

```
국내주식 엔드포인트: uapi/domestic-stock/v1/...   (6곳)
해외주식 엔드포인트: 0곳
```

**QQQ·SOXX 같은 미국 ETF를 직접 주문할 수 없다.** 국내상장 ETF로 우회해야 한다.

| 기능 | 무료 Starter | 유료 패키지 |
|---|---|---|
| 국내 시세·잔고 | ✅ | ✅ |
| 국내 주문 | ✅ **시장가만** | ✅ 지정가 포함 |
| 해외주식 | ❌ | ✅ (추정) |
| 일봉 데이터 | FinanceDataReader 1곳 | FDR + 증권사 API 병합 |
| 실패 재시도 | ❌ | ✅ (`_RequestsProxy`) |
| 증권사 | 한국투자 1곳 | 8곳 (한투·키움·LS·DB·토스·KB·NH·메리츠) |

## 5. 봇의 안전장치 (원본에 내장된 것)

```python
ENABLE_ORDER_EXECUTION = False   # 기본값, True 로 바꿔야 실제 주문
InvestRate = 0                   # 계좌 총액 중 봇에 할당할 비율 (0.1 = 10%)
NOT_PORTFOLIO_SELL = False       # 포트폴리오 밖 종목 매도 여부
accountMode = "REAL"             # REAL / VIRTUAL
```

원본 주석: "기본값은 False이며, 실행 여부는 사용자 본인이 코드를 수정하여 결정해야 합니다."

## 6. 주문 판단 로직 (봇)

```
① 잔고 조회 → TotalMoney = 총평가 × InvestRate
② 목표비중 × TotalMoney = 목표금액
③ 현재 보유 평가액과 갭 계산
④ 갭 ÷ 현재가 = 주문 수량 (정수, 1주 미만 버림)
⑤ 매도 먼저 실행 → 3초 대기 → 매수
```

포트폴리오 밖 종목이 있으면 `NOT_PORTFOLIO_SELL=True`일 때만 매도한다.

## 7. 자격증명 파일 구조

```yaml
REAL_APP_KEY: ''        # 앱키
REAL_APP_SECRET: ''     # 앱시크릿
REAL_CANO: ''           # 계좌번호 8자리
REAL_ACNT_PRDT_CD: ''   # 상품코드 2자리 (예: 01)
REAL_TOKEN_PATH: './kis_real_token.json'
REAL_URL: 'https://openapi.koreainvestment.com:9443'

VIRTUAL_APP_KEY: ''
VIRTUAL_APP_SECRET: ''
VIRTUAL_CANO: ''
VIRTUAL_ACNT_PRDT_CD: ''
VIRTUAL_TOKEN_PATH: './kis_virtual_token.json'
VIRTUAL_URL: 'https://openapivts.koreainvestment.com:29443'
```

## 8. 무료판에 없는 것 (원본 주석 기준)

- `Helper.IsMarketOpen()` — 장 오픈 여부 확인
- 리밸런싱 주기 JSON 상태 저장 (`period_st`) — 매일 실행해도 같은 주기에 중복 리밸런싱 방지
- 위 두 가지는 유료 실전 봇에 구현되어 있다고 명시

## 9. 다운로드 제한

- Google Drive 승인 후 **5일 이내** 다운로드 (지나면 권한 종료, 받은 파일은 영구 사용)

## 10. 실행 예 (GMA Runner 없이 CLI로)

```bash
python3 KIS_KR_Test.py                      # 연동 점검
python3 Static_Asset_Allocation_Test.py     # 백테스트
python3 Static_Asset_Allocation_Efficient_Frontier.py   # 비중 산출
python3 Static_Asset_Allocation_Bot_KR.py   # 드라이런 (주문 안 됨)
```

각 파일 상단 주석에 "오류·수정사항은 게만아 카페 [코드 업데이트 이력] 확인" 안내가 붙어 있다.
