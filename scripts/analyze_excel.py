import pandas as pd
import os

def analyze_excel_file(file_path):
    """Excel 파일을 분석하여 데이터 구조와 내용을 파악합니다."""
    
    print(f"=== Excel 파일 분석: {file_path} ===\n")
    
    try:
        # Excel 파일의 모든 시트 이름 확인
        excel_file = pd.ExcelFile(file_path)
        sheet_names = excel_file.sheet_names
        print(f"시트 개수: {len(sheet_names)}")
        print(f"시트 이름: {sheet_names}\n")
        
        # 각 시트별로 데이터 분석
        for i, sheet_name in enumerate(sheet_names):
            print(f"--- 시트 {i+1}: {sheet_name} ---")
            
            # 시트 데이터 읽기
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            
            print(f"데이터 크기: {df.shape[0]}행 x {df.shape[1]}열")
            print(f"컬럼명: {list(df.columns)}")
            print()
            
            # 데이터 타입 확인
            print("데이터 타입:")
            print(df.dtypes)
            print()
            
            # 기본 통계 정보
            print("기본 통계 정보:")
            print(df.describe(include='all'))
            print()
            
            # 처음 5행 데이터 미리보기
            print("처음 5행 데이터:")
            print(df.head())
            print()
            
            # 결측값 확인
            print("결측값 개수:")
            print(df.isnull().sum())
            print()
            
            # 고유값 개수 (각 컬럼별)
            print("각 컬럼별 고유값 개수:")
            for col in df.columns:
                unique_count = df[col].nunique()
                print(f"  {col}: {unique_count}개")
            print()
            
            print("=" * 50)
            print()
            
    except Exception as e:
        print(f"파일 읽기 오류: {e}")

if __name__ == "__main__":
    # data 폴더의 Excel 파일 분석
    excel_file_path = "../data/맥주광고설문(응답).xlsx"
    
    if os.path.exists(excel_file_path):
        analyze_excel_file(excel_file_path)
    else:
        print(f"파일을 찾을 수 없습니다: {excel_file_path}")
        print("현재 디렉토리의 파일들:")
        for file in os.listdir("."):
            print(f"  {file}")
        print("\ndata 폴더의 파일들:")
        if os.path.exists("data"):
            for file in os.listdir("data"):
                print(f"  {file}")
