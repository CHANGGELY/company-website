import { motion } from "framer-motion";
import { ArrowRight, Sparkles } from "lucide-react";

export function Hero() {
    return (
        <section className="relative min-h-[90vh] flex items-center justify-center pt-20 overflow-hidden bg-black text-white">
            {/* Background Gradients */}
            <div className="absolute top-0 -left-40 w-96 h-96 bg-purple-500/20 rounded-full blur-[128px]" />
            <div className="absolute bottom-0 -right-40 w-96 h-96 bg-blue-500/20 rounded-full blur-[128px]" />

            <div className="container mx-auto px-4 text-center z-10">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.5 }}
                >
                    <div className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-1.5 mb-8">
                        <Sparkles className="w-4 h-4 text-yellow-400" />
                        <span className="text-sm font-medium text-yellow-400">新人首单 1 折优惠中</span>
                    </div>

                    <h1 className="text-4xl md:text-7xl font-bold tracking-tight mb-6 bg-gradient-to-b from-white to-white/60 bg-clip-text text-transparent">
                        交易想法回测包
                    </h1>

                    <p className="text-lg md:text-xl text-white/60 max-w-2xl mx-auto mb-8 leading-relaxed">
                        你是一个想法没落地的交易天才！<br className="hidden md:block" />
                        不要继续拿真钱赌“灵光一闪”，让我们用全量历史数据帮你验证。
                    </p>

                    <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
                        <a
                            href="#contact"
                            className="group h-12 px-8 rounded-full bg-white text-black font-medium flex items-center gap-2 hover:bg-white/90 transition-all hover:scale-105 active:scale-95"
                        >
                            立即私信评估
                            <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                        </a>
                        <a
                            href="#features"
                            className="h-12 px-8 rounded-full border border-white/10 bg-white/5 hover:bg-white/10 text-white font-medium flex items-center justify-center transition-all"
                        >
                            了解服务流程
                        </a>
                    </div>
                </motion.div>
            </div>
        </section>
    );
}
