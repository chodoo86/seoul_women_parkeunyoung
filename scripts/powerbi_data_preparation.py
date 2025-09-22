import pandas as pd
import numpy as np
from datetime import datetime

def prepare_powerbi_data():
    """Power BI용 데이터 정제 및 구조화"""
    
    # 원본 데이터 로드
    df = pd.read_excel("../data/맥주광고설문(응답).xlsx")
    
    print("=== Power BI용 데이터 정제 시작 ===\n")
    
    # 1. 기본 정보 테이블 생성
    print("1. 응답자 기본 정보 테이블 생성...")
    
    basic_info = pd.DataFrame({
        '응답자ID': range(1, len(df) + 1),
        '성별': df['Q1. 귀하의 성별을 선택해주십시오.'],
        '연령': pd.to_numeric(df['Q2. 귀하의 연령을 적어주십시오.'], errors='coerce'),
        '맥주구매경험': df['Q3. 귀하께서는 최근 한 달 내에 캔/병맥주를 구매한 경험이 있으십니까? (무알콜 맥주 포함)'],
        '최근구매브랜드': df['Q5. 최근 1개월 이내 주로 구매하는 맥주 브랜드는 무엇입니까?'],
        '기혼여부': df['DQ1. 기혼 여부'],
        '직업': df['DQ2 . 귀하의 현재 직업은 무엇입니까?'],
        '응답일시': df['타임스탬프']
    })
    
    # 연령대 그룹 생성
    basic_info['연령대'] = pd.cut(basic_info['연령'], 
                                bins=[0, 25, 30, 35, 40, 100], 
                                labels=['25세 이하', '26-30세', '31-35세', '36-40세', '40세 이상'])
    
    # 2. 브랜드 선호도 테이블 생성
    print("2. 브랜드 선호도 테이블 생성...")
    
    brand_preference = []
    brand_columns = [col for col in df.columns if 'Q4. 평소 캔(병) 맥주를 음용하실 때 선호하는 브랜드는 무엇입니까?' in col]
    brand_names = ['켈리', '카스', '테라', '크러쉬', '하이트']
    
    for idx, row in df.iterrows():
        for i, brand in enumerate(brand_names):
            if i < len(brand_columns):
                col = brand_columns[i]
                if pd.notna(row[col]):
                    brand_preference.append({
                        '응답자ID': idx + 1,
                        '브랜드': brand,
                        '선호순위': row[col]
                    })
    
    brand_preference_df = pd.DataFrame(brand_preference)
    
    # 3. 중요 요소 평가 테이블 생성
    print("3. 중요 요소 평가 테이블 생성...")
    
    importance_factors = []
    importance_columns = [col for col in df.columns if 'Q7. 맥주를 구매하실 때 다음 요소들이 얼마나 중요하다고 생각하시나요?' in col]
    factor_names = ['맛/풍미에 대한 만족감', '원산지 / 원료', '가격의 합리성', '구매 용이성', 
                   '브랜드 이미지 / 호감도', '광고의 설득력 / 호감도', '주변 추천 / 입소문', '할인, 1+1 등 가격 프로모션']
    
    for idx, row in df.iterrows():
        for i, factor in enumerate(factor_names):
            if i < len(importance_columns):
                col = importance_columns[i]
                if pd.notna(row[col]):
                    try:
                        score = float(row[col])
                        importance_factors.append({
                            '응답자ID': idx + 1,
                            '중요요소': factor,
                            '중요도점수': score
                        })
                    except:
                        continue
    
    importance_df = pd.DataFrame(importance_factors)
    
    # 4. 테라 만족도 테이블 생성
    print("4. 테라 만족도 테이블 생성...")
    
    terra_satisfaction = []
    terra_columns = [col for col in df.columns if 'Q.11 테라 맥주에 대해 다음 항목별로 만족하시는 정도를 나타내주세요.' in col]
    terra_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                    '구매 용이성 (편의점, 마트 등)', '브랜드 이미지', '광고 및 마케팅이 인상적인 정도', '전반적인 만족도']
    
    for idx, row in df.iterrows():
        for i, factor in enumerate(terra_factors):
            if i < len(terra_columns):
                col = terra_columns[i]
                if pd.notna(row[col]):
                    try:
                        score = float(row[col])
                        terra_satisfaction.append({
                            '응답자ID': idx + 1,
                            '평가항목': factor,
                            '만족도점수': score,
                            '브랜드': '테라'
                        })
                    except:
                        continue
    
    terra_satisfaction_df = pd.DataFrame(terra_satisfaction)
    
    # 5. 카스 만족도 테이블 생성
    print("5. 카스 만족도 테이블 생성...")
    
    cass_satisfaction = []
    cass_columns = [col for col in df.columns if 'Q.11-1 카스 맥주에 대해 다음 항목별로 동의하시는 정도를 나타내주세요.' in col]
    cass_factors = ['맛의 풍미', '목넘김 / 탄산의 정도', '원산지, 원료의 차별성', '합리적인 가격', 
                   '구매 용이성 (편의점, 마트 등)', '브랜드 이미지', '광고 및 마케팅이 인상적인 정도', '전반적인 만족도']
    
    for idx, row in df.iterrows():
        for i, factor in enumerate(cass_factors):
            if i < len(cass_columns):
                col = cass_columns[i]
                if pd.notna(row[col]):
                    try:
                        score = float(row[col])
                        cass_satisfaction.append({
                            '응답자ID': idx + 1,
                            '평가항목': factor,
                            '만족도점수': score,
                            '브랜드': '카스'
                        })
                    except:
                        continue
    
    cass_satisfaction_df = pd.DataFrame(cass_satisfaction)
    
    # 6. 광고 선호도 테이블 생성
    print("6. 광고 선호도 테이블 생성...")
    
    ad_preference = pd.DataFrame({
        '응답자ID': range(1, len(df) + 1),
        '선호광고': df['Q19. 두 광고 중 어떤 광고를 더 선호하시나요?'],
        '선호이유': df['Q19-1. 선택하신 광고를 더 선호하시는 이유를 적어주세요.']
    })
    
    # 7. 테라 광고 평가 테이블 생성
    print("7. 테라 광고 평가 테이블 생성...")
    
    terra_ad_evaluation = []
    terra_ad_columns = [col for col in df.columns if 'Q13. 테라 광고를 시청하신 후 어떤 느낌을 받았나요?' in col]
    terra_ad_factors = ['광고의 내용이 몰입되고 흥미롭다', '광고의 내용이 공감이 간다', '모델이 광고와 잘 어울린다', 
                       '광고가 브랜드의 이미지에 적합하다', '광고를 보고 구매하고 싶은 생각이 든다', '광고가 전반적으로 마음에 든다']
    
    for idx, row in df.iterrows():
        for i, factor in enumerate(terra_ad_factors):
            if i < len(terra_ad_columns):
                col = terra_ad_columns[i]
                if pd.notna(row[col]):
                    try:
                        score = float(row[col])
                        terra_ad_evaluation.append({
                            '응답자ID': idx + 1,
                            '평가항목': factor,
                            '평가점수': score,
                            '브랜드': '테라'
                        })
                    except:
                        continue
    
    terra_ad_evaluation_df = pd.DataFrame(terra_ad_evaluation)
    
    # 8. 카스 광고 평가 테이블 생성
    print("8. 카스 광고 평가 테이블 생성...")
    
    cass_ad_evaluation = []
    cass_ad_columns = [col for col in df.columns if 'Q13-1.카스 광고를 시청하신 후 어떤 느낌을 받았나요?' in col]
    cass_ad_factors = ['광고의 내용이 몰입되고 흥미롭다', '광고의 내용이 공감이 간다', '모델이 광고와 잘 어울린다', 
                      '광고가 브랜드의 이미지에 적합하다', '광고를 보고 구매하고 싶은 생각이 든다', '광고가 전반적으로 마음에 든다']
    
    for idx, row in df.iterrows():
        for i, factor in enumerate(cass_ad_factors):
            if i < len(cass_ad_columns):
                col = cass_ad_columns[i]
                if pd.notna(row[col]):
                    try:
                        score = float(row[col])
                        cass_ad_evaluation.append({
                            '응답자ID': idx + 1,
                            '평가항목': factor,
                            '평가점수': score,
                            '브랜드': '카스'
                        })
                    except:
                        continue
    
    cass_ad_evaluation_df = pd.DataFrame(cass_ad_evaluation)
    
    # 9. 데이터 저장
    print("9. Power BI용 데이터 파일 저장...")
    
    # Excel 파일로 저장 (여러 시트)
    with pd.ExcelWriter('../data_processed/powerbi_data.xlsx', engine='openpyxl') as writer:
        basic_info.to_excel(writer, sheet_name='응답자기본정보', index=False)
        brand_preference_df.to_excel(writer, sheet_name='브랜드선호도', index=False)
        importance_df.to_excel(writer, sheet_name='중요요소평가', index=False)
        terra_satisfaction_df.to_excel(writer, sheet_name='테라만족도', index=False)
        cass_satisfaction_df.to_excel(writer, sheet_name='카스만족도', index=False)
        ad_preference.to_excel(writer, sheet_name='광고선호도', index=False)
        terra_ad_evaluation_df.to_excel(writer, sheet_name='테라광고평가', index=False)
        cass_ad_evaluation_df.to_excel(writer, sheet_name='카스광고평가', index=False)
    
    # CSV 파일로도 저장 (Power BI에서 더 쉽게 로드)
    basic_info.to_csv('../data_processed/powerbi_basic_info.csv', index=False, encoding='utf-8-sig')
    brand_preference_df.to_csv('../data_processed/powerbi_brand_preference.csv', index=False, encoding='utf-8-sig')
    importance_df.to_csv('../data_processed/powerbi_importance.csv', index=False, encoding='utf-8-sig')
    terra_satisfaction_df.to_csv('../data_processed/powerbi_terra_satisfaction.csv', index=False, encoding='utf-8-sig')
    cass_satisfaction_df.to_csv('../data_processed/powerbi_cass_satisfaction.csv', index=False, encoding='utf-8-sig')
    ad_preference.to_csv('../data_processed/powerbi_ad_preference.csv', index=False, encoding='utf-8-sig')
    terra_ad_evaluation_df.to_csv('../data_processed/powerbi_terra_ad_evaluation.csv', index=False, encoding='utf-8-sig')
    cass_ad_evaluation_df.to_csv('../data_processed/powerbi_cass_ad_evaluation.csv', index=False, encoding='utf-8-sig')
    
    print("\n=== 데이터 정제 완료 ===")
    print("생성된 파일들:")
    print("- ../data_processed/powerbi_data.xlsx (모든 테이블이 시트별로 정리)")
    print("- ../data_processed/powerbi_*.csv (각 테이블별 CSV 파일)")
    
    # 데이터 요약 정보 출력
    print(f"\n=== 데이터 요약 ===")
    print(f"응답자 수: {len(basic_info)}명")
    print(f"브랜드 선호도 레코드: {len(brand_preference_df)}개")
    print(f"중요요소 평가 레코드: {len(importance_df)}개")
    print(f"테라 만족도 레코드: {len(terra_satisfaction_df)}개")
    print(f"카스 만족도 레코드: {len(cass_satisfaction_df)}개")
    print(f"광고 선호도 레코드: {len(ad_preference)}개")
    print(f"테라 광고 평가 레코드: {len(terra_ad_evaluation_df)}개")
    print(f"카스 광고 평가 레코드: {len(cass_ad_evaluation_df)}개")

if __name__ == "__main__":
    prepare_powerbi_data()
