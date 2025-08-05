import localFont from "next/font/local";

const suit = localFont({
  src: [
    {
      path: "../public/fonts/SUIT-Regular.woff2",
      weight: "400",
    },
    {
      path: "../public/fonts/SUIT-Medium.woff2",
      weight: "500",
    },
    {
      path: "../public/fonts/SUIT-Bold.woff2",
      weight: "700",
    },
  ],
  variable: "--font-suit",
});

export default suit;
