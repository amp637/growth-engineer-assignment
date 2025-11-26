

import pandas as pd
from pathlib import Path


def preprocess_appsflyer(
    input_path: str = "data_raw/appsflyer.csv",
    output_path: str = "data_processed/appsflyer_processed.csv",
) -> None:
    

    input_path = Path(input_path)
    output_path = Path(output_path)

 
    dtype_map = {
        "Campaign ID": "string",
        "Adset ID": "string",
        "Ad ID": "string",
        "AppsFlyer ID": "string",
        "Customer User ID": "string",
        "Android ID": "string",
        "Advertising ID": "string",
        "IDFA": "string",
        "IDFV": "string",
        "Keywords": "string",
    }

    print(f"[Appsflyer] 원본 데이터 로딩: {input_path}")
    df = pd.read_csv(
        input_path,
        dtype=dtype_map,
        low_memory=False,  
    )

   
    keep_cols = [
        "Event Name",
        "Event Time",
        "Event Revenue",
        "Media Source",
        "Channel",
        "Campaign ID",
        "AppsFlyer ID",
        "Customer User ID",
        "Platform",
    ]
    df = df[keep_cols].copy()

   
    df["Event Time"] = pd.to_datetime(df["Event Time"], errors="coerce")
    
    before = len(df)
    df = df.dropna(subset=["Event Time"])
    after = len(df)
    print(f"[Appsflyer] Event Time 파싱 실패로 제거된 행 수: {before - after}")

    
    df["event_date"] = df["Event Time"].dt.date.astype("string")

   
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Appsflyer] 전처리 완료, 저장 위치: {output_path}")
    print(f"[Appsflyer] 최종 shape: {df.shape}")


def preprocess_apple_adchannel(
    input_path: str = "data_raw/apple_adchannel.csv",
    output_path: str = "data_processed/apple_adchannel_processed.csv",
) -> None:
    

    input_path = Path(input_path)
    output_path = Path(output_path)

    print(f"[Apple] 원본 데이터 로딩: {input_path}")
    df = pd.read_csv(input_path)

    
    keep_cols = [
        "date",
        "campaignId",
        "campaignName",
        "countryOrRegion",
        "adGroupName",
        "impressions",
        "taps",
        "installs",
        "localSpend",
        "billingEvent",
    ]
    df = df[keep_cols].copy()

    
    df = df.rename(
        columns={
            "date": "date",
            "campaignId": "campaign_id",
            "campaignName": "campaign_name",
            "countryOrRegion": "country",
            "adGroupName": "ad_group_name",
            "impressions": "impressions",
            "taps": "clicks",
            "installs": "installs",
            "localSpend": "cost",
            "billingEvent": "billing_event",
        }
    )

    
    df["ad_platform"] = "Apple Search Ads"  
    df["ad_channel"] = "apple"             

    
    numeric_cols = ["impressions", "clicks", "installs", "cost"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.date.astype("string")

    
    cols_order = [
        "date",
        "ad_platform",
        "ad_channel",
        "campaign_id",
        "campaign_name",
        "country",
        "ad_group_name",
        "impressions",
        "clicks",
        "installs",
        "cost",
        "billing_event",
    ]
    df = df[cols_order]

    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Apple] 전처리 완료, 저장 위치: {output_path}")
    print(f"[Apple] 최종 shape: {df.shape}")


def preprocess_moloco_adchannel(
    input_path: str = "data_raw/moloco_adchannel.csv",
    output_path: str = "data_processed/moloco_adchannel_processed.csv",
) -> None:
    

    input_path = Path(input_path)
    output_path = Path(output_path)

    print(f"[Moloco] 원본 데이터 로딩: {input_path}")
    df = pd.read_csv(input_path)

    
    keep_cols = [
        "date",
        "campaign_id",
        "campaign",
        "impressions",
        "clicks",
        "installs",
        "installs_ct",
        "conversions",
        "cost",
        "revenue",
        "af_complete_registration",
        "af_purchase",
        "channel",
    ]
    df = df[keep_cols].copy()

    
    df = df.rename(
        columns={
            "campaign_id": "campaign_id",
            "campaign": "campaign_name",
            "channel": "ad_channel",
            "impressions": "impressions",
            "clicks": "clicks",
            "installs": "installs",
            "cost": "cost",
        }
    )

    
    df["ad_platform"] = "Moloco"        
    
    df["country"] = "KR"                
    df["ad_group_name"] = pd.NA         

    
    df["billing_event"] = "UNKNOWN"

    
    numeric_cols = [
        "impressions",
        "clicks",
        "installs",
        "installs_ct",
        "conversions",
        "cost",
        "revenue",
        "af_complete_registration",
        "af_purchase",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.date.astype("string")

    
    cols_order = [
        "date",
        "ad_platform",
        "ad_channel",
        "campaign_id",
        "campaign_name",
        "country",
        "ad_group_name",
        "impressions",
        "clicks",
        "installs",
        "cost",
        "billing_event",
        "installs_ct",
        "conversions",
        "revenue",
        "af_complete_registration",
        "af_purchase",
    ]
    df = df[cols_order]

    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Moloco] 전처리 완료, 저장 위치: {output_path}")
    print(f"[Moloco] 최종 shape: {df.shape}")


def preprocess_twitter_adchannel(
    input_path: str = "data_raw/twitter_adchannel.csv",
    output_path: str = "data_processed/twitter_adchannel_processed.csv",
) -> None:
    

    input_path = Path(input_path)
    output_path = Path(output_path)

    print(f"[Twitter] 원본 데이터 로딩: {input_path}")
    df = pd.read_csv(input_path, low_memory=False)

    
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    before = len(df)
    df = df.dropna(subset=["date"])
    after = len(df)
    print(f"[Twitter] date 파싱 실패로 제거된 행 수: {before - after}")

    df["date"] = df["date"].dt.date.astype("string")

    
    df = df.rename(
        columns={
            
            "campaign_id": "campaign_id",
            "campaign_name": "campaign_name",
            "impressions": "impressions",
            "clicks": "clicks",
            "mobile_conversion_installs": "installs",
            "mobile_conversion_sign_ups": "complete_registration",
            "mobile_conversion_purchases": "purchases",
            "mobile_conversion_purchases_amount": "revenue",
            "mobile_conversion_spent_credits": "cost",
        }
    )

    
    df["ad_platform"] = "Twitter Ads"  
    df["ad_channel"] = "twitter"        
    df["country"] = "KR"                
    df["ad_group_name"] = pd.NA         
    df["billing_event"] = "UNKNOWN"     

   
    cols_order = [
        
        "date",
        "ad_platform",
        "ad_channel",
        "campaign_id",
        "campaign_name",
        "country",
        "ad_group_name",
        "impressions",
        "clicks",
        "installs",
        "cost",
        "billing_event",
        "complete_registration",
        "purchases",
        "revenue",
    ]
    df = df[cols_order].copy()

    
    numeric_cols = [
        "impressions",
        "clicks",
        "installs",
        "cost",
        "complete_registration",
        "purchases",
        "revenue",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Twitter] 전처리 완료, 저장 위치: {output_path}")
    print(f"[Twitter] 최종 shape: {df.shape}")


def build_unified_adchannel(
    apple_path: str = "data_processed/apple_adchannel_processed.csv",
    moloco_path: str = "data_processed/moloco_adchannel_processed.csv",
    twitter_path: str = "data_processed/twitter_adchannel_processed.csv",
    output_path: str = "data_processed/adchannel_all_processed.csv",
) -> None:


    paths = [Path(apple_path), Path(moloco_path), Path(twitter_path)]
    dfs = []

    for p in paths:
        if p.exists():
            print(f"[Adchannel] 병합 대상 파일 발견: {p}")
            dfs.append(pd.read_csv(p))
        else:
            print(f"[Adchannel] 경고: 파일이 없어 병합에서 제외됨 -> {p}")

    if not dfs:
        print("[Adchannel] 병합할 adchannel 데이터가 없습니다.")
        return

    
    df_all = pd.concat(dfs, ignore_index=True, sort=False)

    
    numeric_cols = [
        "impressions",
        "clicks",
        "installs",
        "cost",
        "installs_ct",
        "conversions",
        "revenue",
        "af_complete_registration",
        "af_purchase",
        "complete_registration",
        "purchases",
    ]
    for col in numeric_cols:
        if col in df_all.columns:
            df_all[col] = pd.to_numeric(df_all[col], errors="coerce").fillna(0)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_all.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Adchannel] 통합 파일 생성 완료: {output_path}")
    print(f"[Adchannel] 최종 shape: {df_all.shape}")