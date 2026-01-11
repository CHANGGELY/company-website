import { Shield, Lock, FileKey } from "lucide-react";

export function FAQ() {
    return (
        <section id="faq" className="py-24 bg-neutral-950 text-white">
            <div className="container mx-auto px-4 max-w-4xl">
                <h2 className="text-3xl font-bold mb-12 text-center">我知道你担心什么 (FAQ)</h2>

                <div className="space-y-8">
                    <div className="flex gap-4 p-6 rounded-2xl bg-black border border-white/5">
                        <div className="shrink-0">
                            <Shield className="w-8 h-8 text-blue-500" />
                        </div>
                        <div>
                            <h3 className="text-xl font-bold mb-2">Q: 你们会偷我的策略自己跑吗？</h3>
                            <p className="text-white/60">
                                A: <strong className="text-white">绝对不会。</strong>
                                你的策略只用于本次“验证服务”。我们承诺不自用实盘、不用于任何自营交易。这一条会直接写入合同。
                            </p>
                        </div>
                    </div>

                    <div className="flex gap-4 p-6 rounded-2xl bg-black border border-white/5">
                        <div className="shrink-0">
                            <FileKey className="w-8 h-8 text-blue-500" />
                        </div>
                        <div>
                            <h3 className="text-xl font-bold mb-2">Q: 知识产权归谁？</h3>
                            <p className="text-white/60">
                                A: <strong className="text-white">归你。</strong>
                                你提供的想法、参数、逻辑，产权全部属于你。我们只是负责施工的“建筑队”。
                            </p>
                        </div>
                    </div>

                    <div className="flex gap-4 p-6 rounded-2xl bg-black border border-white/5">
                        <div className="shrink-0">
                            <Lock className="w-8 h-8 text-blue-500" />
                        </div>
                        <div>
                            <h3 className="text-xl font-bold mb-2">Q: 你们会把策略卖给别人吗？</h3>
                            <p className="text-white/60">
                                A: <strong className="text-white">绝不转售。</strong>
                                我们严格保密，绝不做“同款二次售卖”。如果需要，我们在交付后可以彻底删除所有策略文件。
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
}
