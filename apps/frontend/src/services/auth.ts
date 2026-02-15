// Frontend authentication service using Better Auth
import { createAuthClient } from "better-auth/client";
import { betterAuthClient } from "./auth";

export const client = createAuthClient(betterAuthClient);