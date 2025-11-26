

from etl.transform import (
    preprocess_appsflyer,
    preprocess_apple_adchannel,
    preprocess_moloco_adchannel,
    preprocess_twitter_adchannel,
    build_unified_adchannel,
)
from etl.metrics import save_metrics_summary


def main():
    print("=== [MAIN] ETL 파이프라인 시작 ===")

  
    print("\n[1/6] Appsflyer 전처리 실행...")
    preprocess_appsflyer()

    
    print("\n[2/6] Apple Adchannel 전처리 실행...")
    preprocess_apple_adchannel()

   
    print("\n[3/6] Moloco Adchannel 전처리 실행...")
    preprocess_moloco_adchannel()

   
    print("\n[4/6] Twitter Adchannel 전처리 실행...")
    preprocess_twitter_adchannel()

 
    print("\n[5/6] Adchannel 통합 파일(adchannel_all_processed.csv) 생성...")
    build_unified_adchannel()

    
    print("\n[6/6] 지표 요약(metrics_summary.csv) 생성...")
    save_metrics_summary()

    print("\n=== [MAIN] 전체 파이프라인 완료 ===")


if __name__ == "__main__":
    main()