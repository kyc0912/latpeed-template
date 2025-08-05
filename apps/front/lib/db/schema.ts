import {
  pgTable,
  serial,
  varchar,
  timestamp,
  uuid,
  text,
  integer,
  jsonb,
  doublePrecision,
} from "drizzle-orm/pg-core";

export const paidUsers = pgTable("paid_users", {
  id: serial("id").primaryKey(),
  uuid: uuid("uuid").notNull().unique(),
  status: varchar("status", { length: 20 }).notNull().default("inactive"),
  createdAt: timestamp("created_at").notNull().defaultNow(),
  updatedAt: timestamp("updated_at").notNull().defaultNow(),
  deletedAt: timestamp("deleted_at"),
});

export type TPaidUsersInDB = typeof paidUsers.$inferSelect;

export const userEmail = pgTable("user_email", {
  id: serial("id").primaryKey(),
  name: varchar("name", { length: 255 }).notNull(),
  email: varchar("email", { length: 255 }).notNull(),
  createdAt: timestamp("created_at").notNull().defaultNow(),
  updatedAt: timestamp("updated_at").notNull().defaultNow(),
  deletedAt: timestamp("deleted_at"),
});

export type TUserEmailInDB = typeof userEmail.$inferSelect;
