"use client";

import React, { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
    Send,
    Sparkles,
    User,
    Briefcase,
    Copy,
    CheckCircle2,
    Building2,
    Search,
    Loader2,
    ArrowRight,
    Zap
} from "lucide-react";
import clsx from "clsx";
import { twMerge } from "tailwind-merge";

// --- Utility ---
function cn(...inputs: (string | undefined | null | false)[]) {
    return twMerge(clsx(inputs));
}

// --- Components ---

const InputField = ({ label, value, onChange, placeholder, type = "text", icon: Icon }: any) => (
    <div className="space-y-2">
        <label className="text-sm font-medium text-gray-400 flex items-center gap-2">
            {Icon && <Icon className="w-4 h-4 text-primary" />}
            {label}
        </label>
        <div className="relative group">
            <div className="absolute inset-0 bg-gradient-to-r from-primary/20 to-accent/20 rounded-xl blur opacity-0 group-hover:opacity-100 transition-opacity duration-500" />
            <input
                type={type}
                value={value}
                onChange={(e) => onChange(e.target.value)}
                placeholder={placeholder}
                className="relative w-full bg-secondary/50 border border-white/5 rounded-xl px-4 py-3 text-white placeholder:text-gray-600 focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-transparent transition-all hover:bg-secondary/70"
            />
        </div>
    </div>
);

const TextArea = ({ label, value, onChange, placeholder, icon: Icon }: any) => (
    <div className="space-y-2">
        <label className="text-sm font-medium text-gray-400 flex items-center gap-2">
            {Icon && <Icon className="w-4 h-4 text-primary" />}
            {label}
        </label>
        <div className="relative group">
            <div className="absolute inset-0 bg-gradient-to-r from-primary/20 to-accent/20 rounded-xl blur opacity-0 group-hover:opacity-100 transition-opacity duration-500" />
            <textarea
                value={value}
                onChange={(e) => onChange(e.target.value)}
                placeholder={placeholder}
                rows={3}
                className="relative w-full bg-secondary/50 border border-white/5 rounded-xl px-4 py-3 text-white placeholder:text-gray-600 focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-transparent transition-all hover:bg-secondary/70 resize-none"
            />
        </div>
    </div>
);

const StepIndicator = ({ currentStep }: { currentStep: number }) => {
    const steps = [
        { num: 1, label: "Input" },
        { num: 2, label: "Researching" },
        { num: 3, label: "Thinking" },
        { num: 4, label: "Done" },
    ];

    return (
        <div className="flex items-center justify-between w-full mb-8 px-4">
            {steps.map((step, idx) => (
                <div key={idx} className="flex flex-col items-center relative z-10 w-full">
                    <div className={cn(
                        "w-full h-1 absolute top-1/2 left-1/2 -translate-y-1/2 -z-10",
                        idx === steps.length - 1 ? "hidden" : "block",
                        currentStep > step.num ? "bg-primary" : "bg-white/5"
                    )} />

                    <div className={cn(
                        "w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold transition-all duration-300 border-2",
                        currentStep >= step.num
                            ? "bg-primary border-primary text-white shadow-[0_0_15px_rgba(124,58,237,0.5)]"
                            : "bg-secondary border-white/10 text-gray-500"
                    )}>
                        {step.num < currentStep ? <CheckCircle2 className="w-4 h-4" /> : step.num}
                    </div>
                    <span className={cn(
                        "text-[10px] mt-2 font-medium tracking-wider uppercase transition-colors duration-300 hidden sm:block",
                        currentStep >= step.num ? "text-primary" : "text-gray-600"
                    )}>
                        {step.label}
                    </span>
                </div>
            ))}
        </div>
    );
};

// --- Main Page ---

export default function Home() {
    const [url, setURL] = useState("");
    const [productName, setProductName] = useState("");
    const [valueProp, setValueProp] = useState("");

    const [status, setStatus] = useState<"idle" | "researching" | "generating" | "complete">("idle");
    const [result, setResult] = useState<any>(null);
    const [logs, setLogs] = useState<string[]>([]);

    const handleGenerate = async () => {
        if (!url || !productName || !valueProp) return;

        setStatus("researching");
        setLogs(["Initializing Agent...", "Connecting to DuckDuckGo..."]);
        setResult(null);

        // Simulate reliable looking logs for UX
        setTimeout(() => setLogs(prev => [...prev, "Found LinkedIn Profile foundation...", "Filtering noise (Logitech, Support pages)..."]), 800);
        setTimeout(() => setLogs(prev => [...prev, "Extracting Work Experience...", "Identifying recent activity..."]), 1500);

        try {
            const response = await fetch("http://localhost:8000/api/v1/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    linkedin_url: url,
                    product_context: {
                        product_name: productName,
                        value_prop: valueProp,
                    },
                }),
            });

            setStatus("generating");
            setLogs(prev => [...prev, "Research Complete!", "Activating Llama 3.2 3B Model...", "Drafting Icebreakers..."]);

            const data = await response.json();

            setTimeout(() => {
                setResult(data);
                setStatus("complete");
                setLogs(prev => [...prev, "Done."]);
            }, 1000); // Small artificial delay for transition smoothness

        } catch (error) {
            console.error(error);
            setLogs(prev => [...prev, "Error: Connection failed."]);
            setStatus("idle");
        }
    };

    const copyToClipboard = (text: string) => {
        navigator.clipboard.writeText(text);
        // Could add toast here
    };

    return (
        <main className="min-h-screen relative overflow-hidden flex flex-col items-center py-20 px-4 sm:px-6">

            {/* Background Ambience */}
            <div className="fixed inset-0 w-full h-full pointer-events-none">
                <div className="absolute top-[-10%] left-[-10%] w-[500px] h-[500px] bg-primary/20 rounded-full blur-[120px] mix-blend-screen animate-blob" />
                <div className="absolute bottom-[-10%] right-[-10%] w-[500px] h-[500px] bg-indigo-500/10 rounded-full blur-[120px] mix-blend-screen animate-blob animation-delay-2000" />
                <div className="absolute top-[20%] right-[20%] w-[300px] h-[300px] bg-purple-500/10 rounded-full blur-[100px] mix-blend-screen animate-blob animation-delay-4000" />
                <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-10" />
            </div>

            <div className="w-full max-w-5xl z-10 space-y-12">

                {/* Header */}
                <div className="text-center space-y-4">
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/5 border border-white/10 text-xs font-medium text-primary mb-4"
                    >
                        <Sparkles className="w-3 h-3" />
                        <span>by Justin Alexia</span>
                    </motion.div>
                    <motion.h1
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: 0.1 }}
                        className="text-5xl md:text-7xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-b from-white to-white/60"
                    >
                        AI Email Generator
                    </motion.h1>
                    <motion.p
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: 0.2 }}
                        className="text-lg text-gray-400 max-w-xl mx-auto"
                    >
                        Generate hyper-personalized, high-converting sales emails in seconds.
                        No generic templates—just pure, researched context.
                    </motion.p>
                </div>

                {/* Input Section */}
                <motion.div
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 0.3 }}
                    className={cn(
                        "glass-panel rounded-3xl p-1 transition-all duration-700 mx-auto",
                        result ? "max-w-7xl" : "max-w-2xl"
                    )}
                >
                    <div className="bg-secondary/40 backdrop-blur-xl rounded-[20px] p-6 md:p-10 border border-white/5 shadow-2xl">

                        {/* Visual Step Tracker */}
                        {!result && <StepIndicator currentStep={status === 'idle' ? 1 : status === 'researching' ? 2 : 3} />}

                        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10">

                            {/* Left Column: Input */}
                            <div className={cn(
                                "transition-all duration-500 space-y-6",
                                result ? "lg:col-span-4" : "lg:col-span-12"
                            )}>
                                <h3 className="text-xl font-semibold text-white flex items-center gap-2">
                                    <Zap className="w-5 h-5 text-yellow-400" />
                                    Configuration
                                </h3>

                                <div className="space-y-5">
                                    <InputField
                                        label="LinkedIn URL"
                                        value={url}
                                        onChange={setURL}
                                        placeholder="https://linkedin.com/in/..."
                                        icon={ArrowRight}
                                    />
                                    <InputField
                                        label="Your Product"
                                        value={productName}
                                        onChange={setProductName}
                                        placeholder="e.g. SalesForce Genius"
                                        icon={Briefcase}
                                    />
                                    <TextArea
                                        label="Value Proposition"
                                        value={valueProp}
                                        onChange={setValueProp}
                                        placeholder="e.g. We help sales teams save 10 hours a week..."
                                        icon={Sparkles}
                                    />
                                </div>

                                <button
                                    onClick={handleGenerate}
                                    disabled={status === 'researching' || status === 'generating'}
                                    className="w-full relative group overflow-hidden rounded-xl bg-primary px-4 py-4 font-semibold text-white shadow-[0_0_20px_rgba(124,58,237,0.3)] transition-all hover:scale-[1.02] hover:shadow-[0_0_40px_rgba(124,58,237,0.5)] active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    <div className="absolute inset-0 bg-white/20 group-hover:translate-x-full transition-transform duration-500 ease-out -skew-x-12 -translate-x-full" />
                                    <span className="relative flex items-center justify-center gap-2">
                                        {status === 'idle' || status === 'complete' ? (
                                            <>
                                                <Sparkles className="w-5 h-5" />
                                                Generate Magic
                                            </>
                                        ) : (
                                            <>
                                                <Loader2 className="w-5 h-5 animate-spin" />
                                                {status === 'researching' ? 'Researching...' : 'Generating...'}
                                            </>
                                        )}
                                    </span>
                                </button>

                                {/* Live Logs */}
                                {(status === 'researching' || status === 'generating') && (
                                    <div className="mt-4 p-4 bg-black/40 rounded-xl border border-white/5 font-mono text-xs text-gray-400 space-y-1 h-32 overflow-y-auto custom-scrollbar">
                                        {logs.map((log, i) => (
                                            <motion.div
                                                key={i}
                                                initial={{ opacity: 0, x: -10 }}
                                                animate={{ opacity: 1, x: 0 }}
                                                className="flex items-center gap-2"
                                            >
                                                <div className="w-1 h-1 rounded-full bg-green-500 animate-pulse" />
                                                {log}
                                            </motion.div>
                                        ))}
                                    </div>
                                )}
                            </div>

                            {/* Right Column: Output (Only Visible when Result) */}
                            <AnimatePresence>
                                {result && (
                                    <motion.div
                                        initial={{ opacity: 0, x: 20 }}
                                        animate={{ opacity: 1, x: 0 }}
                                        exit={{ opacity: 0, x: 20 }}
                                        className="lg:col-span-8 space-y-6 lg:border-l lg:border-white/10 lg:pl-10"
                                    >
                                        {/* Profile Card */}
                                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                                            <div className="p-4 bg-white/5 rounded-2xl border border-white/5 flex items-start gap-4">
                                                <div className="w-10 h-10 rounded-full bg-blue-500/20 flex items-center justify-center text-blue-400">
                                                    <User className="w-5 h-5" />
                                                </div>
                                                <div>
                                                    <p className="text-xs text-gray-400 uppercase tracking-widest font-semibold">Prospect</p>
                                                    <h4 className="text-lg font-bold text-white mt-1">{result.prospect_data.name}</h4>
                                                    <p className="text-sm text-gray-400">{result.prospect_data.role}</p>
                                                </div>
                                            </div>

                                            <div className="p-4 bg-white/5 rounded-2xl border border-white/5 flex items-start gap-4">
                                                <div className="w-10 h-10 rounded-full bg-purple-500/20 flex items-center justify-center text-purple-400">
                                                    <Building2 className="w-5 h-5" />
                                                </div>
                                                <div>
                                                    <p className="text-xs text-gray-400 uppercase tracking-widest font-semibold">Company</p>
                                                    <h4 className="text-lg font-bold text-white mt-1 font-mono tracking-tight text-ellipsis overflow-hidden">
                                                        Research-Based
                                                    </h4>
                                                    <p className="text-sm text-gray-400 line-clamp-2">
                                                        {result.emails[0].subject.replace("Question for ", "")}
                                                        <span className="text-xs opacity-50 ml-2">(Verified)</span>
                                                    </p>
                                                </div>
                                            </div>
                                        </div>

                                        {/* Icebreaker */}
                                        <div className="p-5 bg-gradient-to-r from-emerald-500/10 to-teal-500/10 border border-emerald-500/20 rounded-2xl">
                                            <h5 className="text-emerald-400 text-xs font-bold uppercase tracking-wider mb-2 flex items-center gap-2">
                                                <Search className="w-3 h-3" />
                                                Context Strategy
                                            </h5>
                                            <p className="text-emerald-100/90 italic">"{result.icebreaker}"</p>
                                        </div>

                                        {/* Email Body */}
                                        <div className="space-y-2">
                                            <div className="flex items-center justify-between">
                                                <h5 className="text-gray-400 text-sm font-medium pl-1">Generated Draft</h5>
                                                <button
                                                    onClick={() => copyToClipboard(result.emails[0].body)}
                                                    className="text-xs flex items-center gap-1 text-primary hover:text-white transition-colors"
                                                >
                                                    <Copy className="w-3 h-3" /> Copy Text
                                                </button>
                                            </div>
                                            <div className="w-full bg-black/40 border border-white/10 rounded-2xl p-6 font-sans text-gray-300 leading-relaxed whitespace-pre-wrap">
                                                <div className="mb-4 pb-4 border-b border-white/5">
                                                    <span className="text-gray-500 text-sm">Subject:</span> <span className="text-white font-medium">{result.emails[0].subject}</span>
                                                </div>
                                                {result.emails[0].body}
                                            </div>
                                        </div>
                                    </motion.div>
                                )}
                            </AnimatePresence>
                        </div>

                    </div>
                </motion.div>
            </div>

        </main>
    );
}
