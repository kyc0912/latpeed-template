import { exec } from "node:child_process";
import { promises as fs } from "node:fs";
import { promisify } from "node:util";
import * as readline from "node:readline";
import * as path from "node:path";
const execAsync = promisify(exec);

function question(query: string): Promise<string> {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  return new Promise((resolve) =>
    rl.question(query, (ans) => {
      rl.close();
      resolve(ans);
    })
  );
}

async function getPostgresURL(): Promise<string> {
  console.log("Step 1: Setting up Postgres");
  const dbChoice = await question(
    "Do you want to use a local Postgres instance with Docker (L) or a remote Postgres instance (R)? (L/R): "
  );

  if (dbChoice.toLowerCase() === "l") {
    console.log("Setting up local Postgres instance with Docker...");
    await setupLocalPostgres();
    return "postgres://postgres:postgres@localhost:54322/postgres";
  } else {
    console.log(
      "You can find Postgres databases at: https://vercel.com/marketplace?category=databases"
    );
    return await question("Enter your POSTGRES_URL: ");
  }
}

async function setupLocalPostgres() {
  console.log("Checking if Docker is installed...");
  try {
    await execAsync("docker --version");
    console.log("Docker is installed.");
  } catch (error) {
    console.error(
      "Docker is not installed. Please install Docker and try again."
    );
    console.log(
      "To install Docker, visit: https://docs.docker.com/get-docker/"
    );
    process.exit(1);
  }

  console.log("Creating docker-compose.yml file...");
  const dockerComposeContent = `
services:
  postgres:
    image: postgres:16.4-alpine
    container_name: latpeed_template_postgres
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "54322:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
`;

  await fs.writeFile(
    path.join(process.cwd(), "docker-compose.yml"),
    dockerComposeContent
  );
  console.log("docker-compose.yml file created.");

  console.log("Starting Docker container with `docker compose up -d`...");
  try {
    await execAsync("docker compose up -d");
    console.log("Docker container started successfully.");
  } catch (error) {
    console.error(
      "Failed to start Docker container. Please check your Docker installation and try again."
    );
    process.exit(1);
  }
}

async function getProjectInfo(): Promise<{
  name: string;
  description: string;
}> {
  console.log("Step 2: Project Configuration");
  const name = await question("Enter your project name: ");
  const description = await question("Enter your project description: ");
  return { name, description };
}

async function getBackendURL(): Promise<string> {
  console.log("Step 3: Backend Configuration");
  const backendURL = await question(
    "Enter your backend URL (default: http://localhost:8000): "
  );
  return backendURL || "http://localhost:8000";
}

async function getOpenAIAPIKey(): Promise<string> {
  console.log("Step 4: OpenAI API Key Configuration");
  const openAIAPIKey = await question("Enter your OpenAI API Key: ");
  return openAIAPIKey;
}

async function writeEnvFile(envVars: Record<string, string>) {
  console.log("Step 4: Writing environment variables to .env files");
  const envContent = Object.entries(envVars)
    .map(([key, value]) => `${key}=${value}`)
    .join("\n");

  // Root .env 파일 생성
  const rootPath = path.resolve(process.cwd(), "./.env");
  await fs.writeFile(rootPath, envContent);
  console.log("Root .env file created with shared variables.");
}

async function main() {
  const POSTGRES_URL = await getPostgresURL();
  const projectInfo = await getProjectInfo();
  const BACKEND_URL = await getBackendURL();
  const OPENAI_API_KEY = await getOpenAIAPIKey();
  await writeEnvFile({
    POSTGRES_URL,
    PROJECT_NAME: projectInfo.name,
    PROJECT_DESCRIPTION: projectInfo.description,
    BACKEND_URL,
    OPENAI_API_KEY,
  });

  console.log("🎉 Setup completed successfully!");
  console.log("Environment variables saved to:");
  console.log("- Root: ../../.env (shared variables)");
  console.log("- Frontend: ../.env.local (Next.js priority)");
  console.log("- Backend: ../../backend/.env");
  console.log("\nVariables configured:");
  console.log(`- POSTGRES_URL: ${POSTGRES_URL}`);
  console.log(`- PROJECT_NAME: ${projectInfo.name}`);
  console.log(`- PROJECT_DESCRIPTION: ${projectInfo.description}`);
  console.log(`- BACKEND_URL: ${BACKEND_URL}`);
  console.log(`- OPENAI_API_KEY: ${OPENAI_API_KEY}`);
}

main().catch(console.error);
