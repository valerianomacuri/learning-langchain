import { ChatOpenAI } from "@langchain/openai";
import delay from "delay";
import "dotenv/config";

const model = new ChatOpenAI();

const response = await model.invoke("Hi there!");
// console.log(response);
// Hi!

const completions = await model.batch(["Hi there!", "Bye!"]);
// ['Hi!', 'See you!']

for await (const token of await model.stream("Bye!")) {
  process.stdout.write(token.content);
  await delay(50); // velocidad de escritura
  // Good
  // bye
  // !
}
