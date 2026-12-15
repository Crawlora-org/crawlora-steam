import { SteamClient } from "../src/index.js";

const client = new SteamClient({ apiKey: "test-key" });
void client.achievements({"appid": "sample"});
void client.request("steam-achievements", {"appid": "sample"});
const streamResponse: Promise<Response> = client.request("steam-achievements", {"appid": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("steam-achievements", {"appid": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.achievements({"appid": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("steam-achievements", {"appid": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("steam-achievements", {"appid": "sample"}, { responseType: "text" });
void rawText;


void client.chartsConcurrent();
void client.request("steam-charts-concurrent");
// @ts-expect-error The selected operation requires its documented params.
void client.achievements();
