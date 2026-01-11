import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Deep MVP | Personalized Email Generator",
  description: "Generate high-converting sales emails using fine-tuned Llama-3.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${inter.className} min-h-screen bg-[#050505] text-white antialiased`}>
        {children}
      </body>
    </html>
  );
}
