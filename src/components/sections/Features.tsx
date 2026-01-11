import { motion } from "framer-motion";
import { Brain, TrendingUp, XCircle, CheckCircle } from "lucide-react";

export function Features() {
    return (
        <section id="features" className="py-24 bg-black text-white relative overflow-hidden">
            <div className="container mx-auto px-4">
                <div className="text-center mb-16">
                    <h2 className="text-3xl md:text-5xl font-bold mb-6">这不是赌博，这是科学</h2>
                    <p className="text-white/60 text-lg max-w-2xl mx-auto">
                        绝大多数交易者的亏损，都源于“凭感觉”。我们帮你把感觉变成数据。
                    </p>
                </div>

                <div className="grid md:grid-cols-2 gap-12 items-center max-w-5xl mx-auto">
                    {/* Old Way */}
                    <motion.div
                        initial={{ opacity: 0, x: -50 }}
                        whileInView={{ opacity: 1, x: 0 }}
                        viewport={{ once: true }}
                        className="p-8 rounded-3xl bg-neutral-900 border border-white/5 relative group hover:border-red-500/30 transition-colors"
                    >
                        <div className="absolute top-0 right-0 p-4 opacity-50">
                            <XCircle className="w-12 h-12 text-red-500" />
                        </div>
                        <h3 className="text-2xl font-bold mb-6 text-red-500 flex items-center gap-2">
                            <Brain className="w-6 h-6" />
                            你自己交易
                        </h3>
                        <ul className="space-y-4 text-white/70">
                            <li className="flex items-start gap-3">
                                <span className="w-1.5 h-1.5 rounded-full bg-red-500 mt-2" />
                                <p>想到一个点子，但不知道具体胜率</p>
                            </li>
                            <li className="flex items-start gap-3">
                                <span className="w-1.5 h-1.5 rounded-full bg-red-500 mt-2" />
                                <p>只能拿真金白银去试错，亏损惨重</p>
                            </li>
                            <li className="flex items-start gap-3">
                                <span className="w-1.5 h-1.5 rounded-full bg-red-500 mt-2" />
                                <p>输赢全靠运气，心态容易崩盘</p>
                            </li>
                        </ul>
                        <div className="mt-8 pt-6 border-t border-white/10 text-center text-white/40 text-sm">
                            结局：资金越来越少，信心越来越低
                        </div>
                    </motion.div>

                    {/* New Way */}
                    <motion.div
                        initial={{ opacity: 0, x: 50 }}
                        whileInView={{ opacity: 1, x: 0 }}
                        viewport={{ once: true }}
                        className="p-8 rounded-3xl bg-gradient-to-br from-neutral-900 to-green-950/30 border border-green-500/20 relative group hover:border-green-500/50 transition-colors"
                    >
                        <div className="absolute top-0 right-0 p-4 opacity-50">
                            <CheckCircle className="w-12 h-12 text-green-500" />
                        </div>
                        <h3 className="text-2xl font-bold mb-6 text-green-400 flex items-center gap-2">
                            <TrendingUp className="w-6 h-6" />
                            我们的回测服务
                        </h3>
                        <ul className="space-y-4 text-white/80">
                            <li className="flex items-start gap-3">
                                <CheckCircle className="w-5 h-5 text-green-500 shrink-0" />
                                <p>把模糊的想法写成死规则</p>
                            </li>
                            <li className="flex items-start gap-3">
                                <CheckCircle className="w-5 h-5 text-green-500 shrink-0" />
                                <p>用过去3年的历史数据疯狂验证</p>
                            </li>
                            <li className="flex items-start gap-3">
                                <CheckCircle className="w-5 h-5 text-green-500 shrink-0" />
                                <p>明确知道：哪里赚钱？哪里亏钱？</p>
                            </li>
                        </ul>
                        <div className="mt-8 pt-6 border-t border-white/10 bg-green-500/5 -mx-8 -mb-8 pb-8 text-center text-green-400 font-medium">
                            结果：买的不是代码，是“确定性”结论
                        </div>
                    </motion.div>
                </div>
            </div>
        </section>
    );
}
