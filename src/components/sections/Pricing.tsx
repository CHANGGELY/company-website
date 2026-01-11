import { motion } from "framer-motion";
import { Check, Sparkles } from "lucide-react";

const packages = [
    {
        name: "回测落地包",
        price: 888,
        highlight: false,
        features: [
            "策略规则说明书",
            "回测结论报告",
            "100% 源码交付",
            "基础使用教学"
        ]
    },
    {
        name: "策略优化包",
        price: 3888,
        highlight: true,
        badge: "最受欢迎",
        features: [
            "包含回测落地包全部服务",
            "高级量化研究员参与",
            "参数/设计深度优化",
            "打造成赚钱的好策略"
        ]
    },
    {
        name: "实盘部署包",
        price: 8888,
        highlight: false,
        features: [
            "包含策略优化包全部服务",
            "编写实盘代码",
            "手把手部署教学",
            "终身维护服务"
        ]
    }
];

export function Pricing() {
    return (
        <section id="pricing" className="py-24 bg-neutral-950 text-white">
            <div className="container mx-auto px-4">
                <div className="text-center mb-16">
                    <h2 className="text-3xl md:text-5xl font-bold mb-4">透明定价，一步到位</h2>
                    <p className="text-white/60 max-w-xl mx-auto">
                        每一档都包含上一档的全部服务。无论从哪档开始，都是完整体验。
                    </p>
                    <div className="mt-6 inline-flex items-center gap-2 rounded-full border border-yellow-500/30 bg-yellow-500/10 px-4 py-1.5">
                        <Sparkles className="w-4 h-4 text-yellow-400" />
                        <span className="text-sm font-medium text-yellow-400">新人首单 1 折优惠中！</span>
                    </div>
                </div>

                <div className="grid md:grid-cols-3 gap-8 max-w-5xl mx-auto">
                    {packages.map((pkg, idx) => (
                        <motion.div
                            key={idx}
                            initial={{ opacity: 0, y: 20 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: idx * 0.1 }}
                            className={`relative p-8 rounded-3xl border ${pkg.highlight
                                    ? "bg-gradient-to-b from-white/10 to-transparent border-white/20 scale-105"
                                    : "bg-neutral-900/50 border-white/5"
                                }`}
                        >
                            {pkg.badge && (
                                <div className="absolute -top-4 left-1/2 -translate-x-1/2 rounded-full bg-white px-4 py-1 text-xs font-bold text-black">
                                    {pkg.badge}
                                </div>
                            )}
                            <h3 className="text-xl font-bold mb-2">{pkg.name}</h3>
                            <div className="flex items-baseline gap-1 mb-6">
                                <span className="text-4xl font-bold">¥{pkg.price.toLocaleString()}</span>
                                <span className="text-white/40">/次</span>
                            </div>
                            <ul className="space-y-3 mb-8 text-white/70">
                                {pkg.features.map((feature, i) => (
                                    <li key={i} className="flex items-center gap-2">
                                        <Check className="w-5 h-5 text-green-500 shrink-0" />
                                        <span>{feature}</span>
                                    </li>
                                ))}
                            </ul>
                            <a
                                href="#contact"
                                className={`block text-center py-3 rounded-full font-medium ${pkg.highlight
                                        ? "bg-white text-black hover:bg-white/90"
                                        : "bg-white/10 text-white hover:bg-white/20"
                                    } transition-colors`}
                            >
                                立即咨询
                            </a>
                        </motion.div>
                    ))}
                </div>

                <div className="mt-16 max-w-2xl mx-auto text-center text-white/40 text-sm">
                    <p>
                        <strong className="text-white/60">📌 注意：</strong>
                        我们不支持补差价升级。例如：您花 ¥888 购买了回测落地包后，
                        如需策略优化包服务，需支付完整的 ¥3,888（不扣除已付款项）。
                        建议根据需求一次性选购，更划算。
                    </p>
                </div>
            </div>
        </section>
    );
}
