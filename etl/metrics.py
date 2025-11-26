
import pandas as pd


APPSFLYER_PATH = "data_processed/appsflyer_processed.csv"
APPLE_PATH = "data_processed/apple_adchannel_processed.csv"
MOLOCO_PATH = "data_processed/moloco_adchannel_processed.csv"
TWITTER_PATH = "data_processed/twitter_adchannel_processed.csv"


def calculate_appsflyer_metrics() -> dict:

    df = pd.read_csv(APPSFLYER_PATH)

    
    install_users = (
        df[df["Event Name"] == "install"]["AppsFlyer ID"].nunique()
    )

    
    complete_reg_users = (
        df[df["Event Name"] == "af_complete_registration"]["Customer User ID"].nunique()
    )

    
    purchase_count = df[df["Event Name"] == "af_purchase"].shape[0]

   
    purchase_users = (
        df[df["Event Name"] == "af_purchase"]["Customer User ID"].nunique()
    )

    
    cvr_install_to_reg = (
        complete_reg_users / install_users if install_users > 0 else 0
    )
    cvr_reg_to_purchase = (
        purchase_users / complete_reg_users if complete_reg_users > 0 else 0
    )

    metrics = {
        
        "install_users": install_users,
        "complete_registration_users": complete_reg_users,
        "purchase_count": purchase_count,
        "purchase_users": purchase_users,
        "cvr_install_to_reg": round(cvr_install_to_reg, 4),
        "cvr_reg_to_purchase": round(cvr_reg_to_purchase, 4),
    }

    return metrics



def calculate_cost_metrics():
    
    df_apple = pd.read_csv(APPLE_PATH)
    df_moloco = pd.read_csv(MOLOCO_PATH)
    df_twitter = pd.read_csv(TWITTER_PATH)

    df_ads = pd.concat([df_apple, df_moloco, df_twitter], ignore_index=True)

    
    by_channel = (
        df_ads.groupby("ad_channel")
        .agg(
            impressions=("impressions", "sum"),
            clicks=("clicks", "sum"),
            installs=("installs", "sum"),
            cost=("cost", "sum"),
        )
        .reset_index()
    )

    
    total_cost = df_ads["cost"].sum()

    
    af_metrics = calculate_appsflyer_metrics()
    install_users = af_metrics["install_users"]
    complete_reg_users = af_metrics["complete_registration_users"]
    purchase_count = af_metrics["purchase_count"]
    purchase_users = af_metrics["purchase_users"]

    
    cpa_purchase = total_cost / purchase_count if purchase_count > 0 else 0

    
    cac_install = total_cost / install_users if install_users > 0 else 0

    
    cac_signup = total_cost / complete_reg_users if complete_reg_users > 0 else 0

    
    cac_purchase = total_cost / purchase_users if purchase_users > 0 else 0

    summary = {
        "total_cost": round(total_cost, 2),
        "CPA_Purchase": round(cpa_purchase, 2),
        "CAC_Install": round(cac_install, 2),
        "CAC_Signup": round(cac_signup, 2),
        "CAC_Purchase": round(cac_purchase, 2),
    }

    return by_channel, summary



def save_metrics_summary(
    output_path: str = "data_processed/metrics_summary.csv",
) -> None:
    
    af_metrics = calculate_appsflyer_metrics()
    _, cost_summary = calculate_cost_metrics()

 
    merged = {**af_metrics, **cost_summary}

    df_out = pd.DataFrame([merged])
    df_out.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"[Metrics] Summary saved to {output_path}")
    print("[Metrics] Summary values:")
    for k, v in merged.items():
        print(f"  - {k}: {v}")



if __name__ == "__main__":
    save_metrics_summary()