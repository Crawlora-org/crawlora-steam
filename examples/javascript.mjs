import { SteamClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SteamClient({ apiKey });

  const search = await client.search({ term: "Counter-Strike 2" });
  console.log("search", search);
  const guides = await client.guides({ appid: "730" });
  console.log("guides", guides);
