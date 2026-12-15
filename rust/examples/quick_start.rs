use crawlora_steam::{Client, ModelSteamSearchResponseDoc, SteamSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .steam
        .search(SteamSearchParams {
            term: Some("Counter-Strike 2".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelSteamSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
