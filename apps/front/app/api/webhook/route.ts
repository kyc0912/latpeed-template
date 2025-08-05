import { NextRequest, NextResponse } from "next/server";

export async function POST(request: NextRequest) {
  const body = await request.json();

  try {
    // 래피드 웹훅 호출 시 받는 데이터
    const data = body.payment.forms[0].answer;

    return NextResponse.json({ message: "Webhook received" });
  } catch (err) {
    console.error(err);
    return NextResponse.json(
      { message: "Webhook received but failed to set active" },
      { status: 500 }
    );
  }
}
