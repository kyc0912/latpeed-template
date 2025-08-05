import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Separator } from "@/components/ui/separator";

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center h-screen px-4 gap-7">
      <div
        className="relative leading-none w-full max-w-[550px]"
        style={{
          gridTemplateColumns: "max-content",
          gridTemplateRows: "max-content",
        }}
      >
        <div className="text-accent-orange text-center font-medium mt-2 sm:mt-0">
          <p className="tg-medium-16 whitespace-pre">팔 매(賣), 서로 상(相)</p>
          <p className="tg-regular-14 whitespace-pre">
            영업 기간: 7월 2일~7월 19일까지
          </p>
        </div>
      </div>
      <Separator className="w-full max-w-[550px] bg-accent-orange/40" />
      <div className="flex flex-col gap-5 items-start text-static-white text-center w-full max-w-[550px]">
        <div className="w-full">
          <p className="tg-medium-16">
            {"'관상'으로 사람의 기운을 읽듯"}
            <br />
            {"이곳에서는 '매상'으로 상세페이지의 팔리는 기운을 살펴봅니다."}
          </p>
        </div>
        <div className="w-full">
          <p className="tg-medium-16">
            잘 파는 운은 타고나는 게 아니라, 잘 팔릴 흐름으로 만들어 가는 것.
            <br />딱 30초만에 알려 드릴게요. 지금 그 페이지가 진짜 고객을
            사로잡고 있는지.
          </p>
        </div>
      </div>
      <Link href="/main" className="w-fit max-w-[550px]">
        <Button
          type="button"
          size="lg"
          className="w-full bg-accent-orange hover:bg-accent-orange/90 h-11 sm:h-12 text-static-black tg-medium-16"
        >
          매상 운세풀이 받기
        </Button>
      </Link>
      <Separator className="w-full max-w-[550px] bg-accent-orange/40" />
      <div className="text-accent-orange tg-regular-14 text-center w-full max-w-[550px]">
        <div className="leading-[20px] sm:leading-[24px] gap-1.5 flex flex-col items-center">
          <p>1인 기업을 위한 가장 쉬운 판매 도구, 래피드에서 만들었어요.</p>
          <div className="flex items-center justify-center gap-1">
            <img src="/LatpeedLogo.png" alt="logo" className="w-4 h-4" />
            <p className="font-[700] text-[13px] leading-[16px] tracking-[-0.4px]">
              Latpeed
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
