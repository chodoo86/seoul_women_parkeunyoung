import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

def create_visualizations():
    """맥주 광고 설문 데이터 시각화"""
    
    # 데이터 로드
    df = pd.read_excel("../data/맥주광고설문(응답).xlsx")
    
    # 1. 응답자 기본 정보 시각화
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('맥주 광고 설문 응답자 기본 정보', fontsize=16, fontweight='bold')
    
    # 성별 분포
    gender_data = df['Q1. 귀하의 성별을 선택해주십시오.'].value_counts()
    axes[0, 0].pie(gender_data.values, labels=gender_data.index, autopct='%1.1f%%', startangle=90)
    axes[0, 0].set_title('성별 분포')
    
    # 연령 분포
    age_data = df['Q2. 귀하의 연령을 적어주십시오.'].dropna()
    age_numeric = pd.to_numeric(age_data, errors='coerce')
    axes[0, 1].hist(age_numeric, bins=10, edgecolor='black', alpha=0.7)
    axes[0, 1].set_title('연령 분포')
    axes[0, 1].set_xlabel('연령')
    axes[0, 1].set_ylabel('응답자 수')
    
    # 맥주 구매 경험
    purchase_data = df['Q3. 귀하께서는 최근 한 달 내에 캔/병맥주를 구매한 경험이 있으십니까? (무알콜 맥주 포함)'].value_counts()
    axes[1, 0].bar(purchase_data.index, purchase_data.values)
    axes[1, 0].set_title('최근 1개월 맥주 구매 경험')
    axes[1, 0].set_ylabel('응답자 수')
    
    # 최근 구매 브랜드 (상위 5개)
    recent_brand = df['Q5. 최근 1개월 이내 주로 구매하는 맥주 브랜드는 무엇입니까?'].value_counts().head(5)
    axes[1, 1].barh(recent_brand.index, recent_brand.values)
    axes[1, 1].set_title('최근 구매 브랜드 (상위 5개)')
    axes[1, 1].set_xlabel('응답자 수')
    
    plt.tight_layout()
    plt.savefig('../visualizations/basic_info.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 2. 맥주 구매 시 중요 요소 분석
    plt.figure(figsize=(12, 8))
    
    importance_columns = [col for col in df.columns if 'Q7. 맥주를 구매하실 때 다음 요소들이 얼마나 중요하다고 생각하시나요?' in col]
    importance_factors = ['맛/풍미에 대한 만족감', '원산지 / 원료', '가격의 합리성', '구매 용이성', 
                         '브랜드 이미지 / 호감도', '광고의 설득력 / 호감도', '주변 추천 / 입소문', '할인, 1+1 등 가격 프로모션']
    
    importance_scores = []
    for i, factor in enumerate(importance_factors):
        if i < len(importance_columns):
            col = importance_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    importance_scores.append(numeric_data.mean())
                else:
                    importance_scores.append(0)
            else:
                importance_scores.append(0)
        else:
            importance_scores.append(0)
    
    # 막대 그래프
    bars = plt.bar(range(len(importance_factors)), importance_scores, color='skyblue', edgecolor='navy')
    plt.title('맥주 구매 시 중요 요소 (5점 척도)', fontsize=14, fontweight='bold')
    plt.xlabel('중요 요소')
    plt.ylabel('평균 점수')
    plt.xticks(range(len(importance_factors)), importance_factors, rotation=45, ha='right')
    plt.ylim(0, 5)
    
    # 값 표시
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                f'{height:.2f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('../visualizations/importance_factors.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 3. 테라 vs 카스 만족도 비교
    plt.figure(figsize=(15, 10))
    
    # 테라 만족도 데이터
    terra_columns = [col for col in df.columns if 'Q.11 테라 맥주에 대해 다음 항목별로 만족하시는 정도를 나타내주세요.' in col]
    terra_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                    '구매 용이성', '브랜드 이미지', '광고 및 마케팅', '전반적인 만족도']
    
    terra_scores = []
    for i, factor in enumerate(terra_factors):
        if i < len(terra_columns):
            col = terra_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    terra_scores.append(numeric_data.mean())
                else:
                    terra_scores.append(0)
            else:
                terra_scores.append(0)
        else:
            terra_scores.append(0)
    
    # 카스 만족도 데이터
    cass_columns = [col for col in df.columns if 'Q.11-1 카스 맥주에 대해 다음 항목별로 동의하시는 정도를 나타내주세요.' in col]
    cass_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                   '구매 용이성', '브랜드 이미지', '광고 및 마케팅', '전반적인 만족도']
    
    cass_scores = []
    for i, factor in enumerate(cass_factors):
        if i < len(cass_columns):
            col = cass_columns[i]
            factor_data = df[col].dropna()
            if len(factor_data) > 0:
                numeric_data = pd.to_numeric(factor_data, errors='coerce').dropna()
                if len(numeric_data) > 0:
                    cass_scores.append(numeric_data.mean())
                else:
                    cass_scores.append(0)
            else:
                cass_scores.append(0)
        else:
            cass_scores.append(0)
    
    # 비교 차트
    x = np.arange(len(terra_factors))
    width = 0.35
    
    bars1 = plt.bar(x - width/2, terra_scores, width, label='테라', color='lightblue', edgecolor='navy')
    bars2 = plt.bar(x + width/2, cass_scores, width, label='카스', color='lightcoral', edgecolor='darkred')
    
    plt.title('테라 vs 카스 만족도 비교 (5점 척도)', fontsize=14, fontweight='bold')
    plt.xlabel('평가 항목')
    plt.ylabel('평균 점수')
    plt.xticks(x, terra_factors, rotation=45, ha='right')
    plt.legend()
    plt.ylim(0, 5)
    
    # 값 표시
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                    f'{height:.2f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('../visualizations/brand_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4. 광고 선호도
    plt.figure(figsize=(10, 6))
    
    ad_preference = df['Q19. 두 광고 중 어떤 광고를 더 선호하시나요?'].value_counts()
    colors = ['lightblue', 'lightcoral']
    wedges, texts, autotexts = plt.pie(ad_preference.values, labels=ad_preference.index, 
                                      autopct='%1.1f%%', startangle=90, colors=colors)
    
    plt.title('테라 vs 카스 광고 선호도', fontsize=14, fontweight='bold')
    
    # 값 표시
    for i, (wedge, autotext) in enumerate(zip(wedges, autotexts)):
        autotext.set_text(f'{ad_preference.values[i]}명\n({ad_preference.values[i]/sum(ad_preference.values)*100:.1f}%)')
    
    plt.tight_layout()
    plt.savefig('../visualizations/ad_preference.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("시각화 완료! 다음 파일들이 생성되었습니다:")
    print("- ../visualizations/basic_info.png: 응답자 기본 정보")
    print("- ../visualizations/importance_factors.png: 맥주 구매 시 중요 요소")
    print("- ../visualizations/brand_comparison.png: 테라 vs 카스 만족도 비교")
    print("- ../visualizations/ad_preference.png: 광고 선호도")

if __name__ == "__main__":
    create_visualizations()
