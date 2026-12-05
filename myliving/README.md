# myliving — 상품 소개 페이지

기영희님의 네이버 스마트스토어 **myliving(마이리빙)** 과 쿠팡 마이샵 **(주)준본** 의 대표 상품 두 가지를 소개하고, 각 스토어로 연결하는 한 페이지 웹사이트입니다.

- 웹 주소(임시): https://yosulsuper-ship-it.github.io/440years-two-chuseok/myliving/
  - 전용 저장소 `myliving` 이 만들어지면 https://yosulsuper-ship-it.github.io/myliving/ 로 옮기고 `index.html` 의 og:url·og:image 주소만 바꾸면 됩니다.
- 스토어: https://smartstore.naver.com/hiliving
- 쿠팡 마이샵((주)준본): https://shop.coupang.com/A00877477
- 생활/건강 카테고리: https://smartstore.naver.com/hiliving/category/50000008

## 소개하는 상품

| 상품 | 가격(스마트스토어) | 스마트스토어 |
|---|---|---|
| 마마르떼 30 오일스킬렛 | 950,000원 | https://smartstore.naver.com/hiliving/products/12604118710 |
| 라파 402 VIP 골드 (의료용 레이저 조사기) | 1,540,000원 | https://smartstore.naver.com/hiliving/products/11966613486 |

두 상품 모두 쿠팡 마이샵((주)준본, https://shop.coupang.com/A00877477)에서도 판매하며,
상품 카드·상세·스토어 안내·푸터의 `쿠팡 마이샵에서 보기` 버튼이 이 주소로 연결됩니다.
쿠팡 쪽 가격·배송 조건은 스마트스토어와 다를 수 있어, 페이지에는 스마트스토어 가격만 표시하고 거래 조건은 각 스토어 상품 페이지를 기준으로 안내합니다.

라파 402 VIP 골드는 식품의약품안전처 허가 3등급 의료기기(제허 04-1227호, 제조사 메디펄스 주식회사)이며,
사용 목적은 슬관절 퇴행성 관절염(골관절염) 환자의 통증 완화(치료)입니다.
페이지에는 의료기기 법정 고지 문구를 넣었고, 과장·체험담 문구는 넣지 않았습니다.

## 파일

- `index.html` — 페이지 전체(스타일 포함, 단일 파일)
- `assets/mamarte-skillet.jpg` — 마마르떼 30 오일스킬렛 제품 사진
- `assets/rafa-402.jpg` — 라파 402 VIP 골드 제품 사진
- `assets/og.png` — 카카오톡·SNS 공유 미리보기 이미지 (1200×630)
- `assets/favicon.svg` — 브라우저 탭 아이콘

## 고칠 때

- **쿠팡 링크 변경**: `index.html` 의 `shop.coupang.com/A00877477` 을 찾아 바꿉니다(상품 카드 2·상세 2·스토어 안내 1·푸터 1, 모두 6곳).
- **가격 변경**: `950,000원` / `1,540,000원` 을 찾아 바꿉니다(카드·상세·구조화 데이터에 모두 있습니다).
- **스토어 링크 변경**: `smartstore.naver.com/hiliving` 주소를 바꿉니다.
