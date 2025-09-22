# 🍺 맥주 광고 설문 데이터 분석 프로젝트

## 📁 프로젝트 구조

```
100_박은영/
├── data/                          # 원본 데이터
│   └── 맥주광고설문(응답).xlsx
├── data_processed/                # 처리된 데이터
│   ├── powerbi_data.xlsx         # Power BI용 통합 데이터
│   ├── powerbi_basic_info.csv    # 응답자 기본 정보
│   ├── powerbi_brand_preference.csv
│   ├── powerbi_importance.csv
│   ├── powerbi_terra_satisfaction.csv
│   ├── powerbi_cass_satisfaction.csv
│   ├── powerbi_ad_preference.csv
│   ├── powerbi_terra_ad_evaluation.csv
│   └── powerbi_cass_ad_evaluation.csv
├── scripts/                       # 분석 스크립트
│   ├── analyze_excel.py          # 기본 데이터 분석
│   ├── detailed_analysis.py      # 상세 분석
│   ├── visualization.py          # 시각화 생성
│   └── powerbi_data_preparation.py # Power BI용 데이터 정제
├── visualizations/               # 생성된 차트 및 그래프
│   ├── basic_info.png           # 응답자 기본 정보
│   ├── importance_factors.png   # 중요 요소 분석
│   ├── brand_comparison.png     # 브랜드 비교
│   └── ad_preference.png        # 광고 선호도
├── documentation/                # 문서 및 보고서
│   ├── analysis_report.md       # 분석 결과 보고서
│   └── PowerBI_Dashboard_Guide.md # Power BI 가이드
├── powerbi/                      # Power BI 관련 파일
│   └── PowerBI_DAX_Measures.txt # DAX 측정값 모음
├── analysis/                     # 추가 분석 결과 (향후 확장)
├── venv/                        # Python 가상환경
└── README.md                    # 프로젝트 설명서
```

## 🚀 프로젝트 개요

이 프로젝트는 **테라와 카스 맥주의 광고 효과**를 분석하기 위한 설문 데이터 분석 프로젝트입니다.

### 📊 주요 분석 내용

- **응답자 특성 분석**: 성별, 연령, 구매 경험
- **브랜드 선호도 분석**: 테라 vs 카스 비교
- **광고 효과 분석**: 광고 선호도 및 평가
- **구매 결정 요인 분석**: 중요 요소별 평가

### 🎯 주요 발견사항

- **총 응답자**: 56명 (여성 73.2%, 평균 연령 30.3세)
- **광고 선호도**: 카스 48.2% vs 테라 16.1%
- **브랜드 선호도**: 테라(31명) > 카스(29명)
- **실제 구매**: 카스(15명) > 테라(10명)

## 🛠️ 사용 방법

### 1. 환경 설정

```bash
# 가상환경 활성화
.\venv\Scripts\Activate.ps1

# 필요한 패키지 설치 (이미 설치됨)
pip install pandas openpyxl matplotlib seaborn
```

### 2. 데이터 분석 실행

```bash
# 기본 분석
python scripts/analyze_excel.py

# 상세 분석
python scripts/detailed_analysis.py

# 시각화 생성
python scripts/visualization.py

# Power BI용 데이터 준비
python scripts/powerbi_data_preparation.py
```

### 3. Power BI 대시보드 구축

1. `documentation/PowerBI_Dashboard_Guide.md` 참고
2. `data_processed/powerbi_data.xlsx` 파일을 Power BI에 로드
3. `powerbi/PowerBI_DAX_Measures.txt`의 DAX 측정값 활용

## 📈 생성된 시각화

- **basic_info.png**: 응답자 기본 정보 (성별, 연령, 구매경험)
- **importance_factors.png**: 맥주 구매 시 중요 요소 분석
- **brand_comparison.png**: 테라 vs 카스 만족도 비교
- **ad_preference.png**: 광고 선호도 분석

## 📋 데이터 설명

### 원본 데이터

- **파일**: `data/맥주광고설문(응답).xlsx`
- **응답자 수**: 56명
- **설문 기간**: 2025년 4월 10일 ~ 4월 15일
- **주요 질문**: 브랜드 선호도, 광고 평가, 구매 결정 요인

### 처리된 데이터

- **Power BI 최적화**: 8개 테이블로 구조화
- **관계형 데이터베이스**: 응답자ID 기준으로 연결
- **다양한 형식**: Excel, CSV 파일 제공

## 🔧 기술 스택

- **Python**: 데이터 분석 및 시각화
- **Pandas**: 데이터 처리 및 분석
- **Matplotlib/Seaborn**: 시각화
- **Power BI**: 대시보드 구축
- **Excel**: 데이터 저장 및 공유

## 📚 추가 자료

- **분석 보고서**: `documentation/analysis_report.md`
- **Power BI 가이드**: `documentation/PowerBI_Dashboard_Guide.md`
- **DAX 측정값**: `powerbi/PowerBI_DAX_Measures.txt`

## 🎯 향후 계획

1. **추가 분석**: 고급 통계 분석 및 머신러닝 적용
2. **대시보드 확장**: 실시간 데이터 업데이트 기능
3. **협업 기능**: 팀 공유 및 의견 수집 기능

---

**프로젝트 생성일**: 2025년 1월 27일
**마지막 업데이트**: 2025년 1월 27일
**분석 도구**: Python, Power BI


