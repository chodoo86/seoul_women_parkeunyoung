import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter

# 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

def detailed_analysis():
    """맥주 광고 설문 데이터에 대한 상세 분석"""
    
    # 데이터 로드
    df = pd.read_excel("../data/맥주광고설문(응답).xlsx")
    
    print("=== 맥주 광고 설문 데이터 상세 분석 ===\n")
    
    # 1. 응답자 기본 정보 분석
    print("1. 응답자 기본 정보")
    print("-" * 30)
    
    # 성별 분포
    gender_dist = df['Q1. 귀하의 성별을 선택해주십시오.'].value_counts()
    print(f"성별 분포:")
    for gender, count in gender_dist.items():
        print(f"  {gender}: {count}명 ({count/len(df)*100:.1f}%)")
    print()
    
    # 연령 분포
    age_data = df['Q2. 귀하의 연령을 적어주십시오.'].dropna()
    age_numeric = pd.to_numeric(age_data, errors='coerce')
    print(f"연령 분포:")
    print(f"  평균 연령: {age_numeric.mean():.1f}세")
    print(f"  최소 연령: {age_numeric.min():.0f}세")
    print(f"  최대 연령: {age_numeric.max():.0f}세")
    print(f"  중간값: {age_numeric.median():.1f}세")
    print()
    
    # 2. 맥주 구매 경험 분석
    print("2. 맥주 구매 경험")
    print("-" * 30)
    purchase_exp = df['Q3. 귀하께서는 최근 한 달 내에 캔/병맥주를 구매한 경험이 있으십니까? (무알콜 맥주 포함)'].value_counts()
    for exp, count in purchase_exp.items():
        print(f"  {exp}: {count}명 ({count/len(df)*100:.1f}%)")
    print()
    
    # 3. 선호 브랜드 분석
    print("3. 선호 브랜드 분석")
    print("-" * 30)
    
    # 각 브랜드별 선호도
    brand_columns = [col for col in df.columns if 'Q4. 평소 캔(병) 맥주를 음용하실 때 선호하는 브랜드는 무엇입니까?' in col]
    brand_names = ['켈리', '카스', '테라', '크러쉬', '하이트']
    
    for i, brand in enumerate(brand_names):
        if i < len(brand_columns):
            col = brand_columns[i]
            brand_data = df[col].dropna()
            if len(brand_data) > 0:
                print(f"  {brand}: {len(brand_data)}명이 선택")
                if len(brand_data) > 0:
                    print(f"    선택 이유: {brand_data.value_counts().to_dict()}")
    print()
    
    # 4. 최근 구매 브랜드 분석
    print("4. 최근 구매 브랜드")
    print("-" * 30)
    recent_brand = df['Q5. 최근 1개월 이내 주로 구매하는 맥주 브랜드는 무엇입니까?'].value_counts()
    for brand, count in recent_brand.items():
        print(f"  {brand}: {count}명 ({count/len(df)*100:.1f}%)")
    print()
    
    # 5. 맥주 구매 시 중요 요소 분석
    print("5. 맥주 구매 시 중요 요소 (5점 척도)")
    print("-" * 30)
    
    importance_columns = [col for col in df.columns if 'Q7. 맥주를 구매하실 때 다음 요소들이 얼마나 중요하다고 생각하시나요?' in col]
    importance_factors = ['맛/풍미에 대한 만족감', '원산지 / 원료', '가격의 합리성', '구매 용이성', 
                         '브랜드 이미지 / 호감도', '광고의 설득력 / 호감도', '주변 추천 / 입소문', '할인, 1+1 등 가격 프로모션']
    
    for i, factor in enumerate(importance_factors):
        if i < len(importance_columns):
            col = importance_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                # 숫자로 변환
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    print(f"  {factor}: 평균 {numeric_data.mean():.2f}점")
    print()
    
    # 6. 테라 맥주 만족도 분석
    print("6. 테라 맥주 만족도 (5점 척도)")
    print("-" * 30)
    
    terra_columns = [col for col in df.columns if 'Q.11 테라 맥주에 대해 다음 항목별로 만족하시는 정도를 나타내주세요.' in col]
    terra_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                    '구매 용이성 (편의점, 마트 등)', '브랜드 이미지', '광고 및 마케팅이 인상적인 정도', '전반적인 만족도']
    
    for i, factor in enumerate(terra_factors):
        if i < len(terra_columns):
            col = terra_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    print(f"  {factor}: 평균 {numeric_data.mean():.2f}점")
    print()
    
    # 7. 카스 맥주 만족도 분석
    print("7. 카스 맥주 만족도 (5점 척도)")
    print("-" * 30)
    
    cass_columns = [col for col in df.columns if 'Q.11-1 카스 맥주에 대해 다음 항목별로 동의하시는 정도를 나타내주세요.' in col]
    cass_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                   '구매 용이성 (편의점, 마트 등)', '브랜드 이미지', '광고 및 마케팅이 인상적인 정도', '전반적인 만족도']
    
    for i, factor in enumerate(cass_factors):
        if i < len(cass_columns):
            col = cass_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    print(f"  {factor}: 평균 {numeric_data.mean():.2f}점")
    print()
    
    # 8. 광고 선호도 비교
    print("8. 테라 vs 카스 광고 선호도")
    print("-" * 30)
    ad_preference = df['Q19. 두 광고 중 어떤 광고를 더 선호하시나요?'].value_counts()
    for ad, count in ad_preference.items():
        print(f"  {ad}: {count}명 ({count/len(df)*100:.1f}%)")
    print()
    
    # 9. 선호 이유 분석
    print("9. 광고 선호 이유 (주요 키워드)")
    print("-" * 30)
    preference_reasons = df['Q19-1. 선택하신 광고를 더 선호하시는 이유를 적어주세요.'].dropna()
    if len(preference_reasons) > 0:
        print("주요 선호 이유:")
        for i, reason in enumerate(preference_reasons.head(10), 1):
            print(f"  {i}. {reason}")
    print()
    
    # 10. 결측값 분석
    print("10. 결측값 분석")
    print("-" * 30)
    missing_data = df.isnull().sum()
    high_missing = missing_data[missing_data > 0].sort_values(ascending=False)
    print("결측값이 많은 컬럼 (상위 10개):")
    for col, count in high_missing.head(10).items():
        print(f"  {col}: {count}개 ({count/len(df)*100:.1f}%)")
    print()
    
    print("=== 분석 완료 ===")

if __name__ == "__main__":
    detailed_analysis()
