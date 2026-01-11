import { Helmet, HelmetProvider } from 'react-helmet-async';
import { Header } from "@/components/layout/Header";
import { Hero } from "@/components/sections/Hero";
import { Features } from "@/components/sections/Features";
import { Pricing } from "@/components/sections/Pricing";
import { FAQ } from "@/components/sections/FAQ";
import { CTA } from "@/components/sections/CTA";
import { Footer } from "@/components/layout/Footer";

function App() {
  return (
    <HelmetProvider>
      <div className="min-h-screen bg-black text-foreground font-sans selection:bg-white/20">
        <Helmet>
          <title>杭州嘉明电化科技有限公司 - 交易想法回测包 | 首单1折</title>
          <meta name="description" content="您的交易想法值多少钱？不要凭感觉赌博，用全量历史数据验证灵光一闪。新人首单1折，把想法变成策略与结论。专业量化团队为您服务。" />
          <meta name="keywords" content="量化交易, 策略回测, 加密货币, 交易策略, 杭州嘉明电化" />
        </Helmet>

        <Header />

        <main>
          <Hero />
          <Features />
          <Pricing />
          <FAQ />
          <CTA />
        </main>

        <Footer />
      </div>
    </HelmetProvider>
  )
}

export default App
