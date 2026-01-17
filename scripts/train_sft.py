# -----------------------------
# Disable TensorFlow completely
# -----------------------------
import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

import torch
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling
)
from peft import LoraConfig, get_peft_model

# -----------------------------
# Config
# -----------------------------

BASE_MODEL = "distilgpt2"

# ⚠️ Make sure this file exists
DATA_PATH = "data/train.json"

OUTPUT_DIR = "outputs/tinyllama-ipl-lora"

MAX_LENGTH = 512
BATCH_SIZE = 1
GRAD_ACCUM =2
EPOCHS = 1
LR = 2e-4

# -----------------------------
# Device (M1 safe)
# -----------------------------

device = "mps" if torch.backends.mps.is_available() else "cpu"
print(f"Using device: {device}")

# -----------------------------
# Load dataset
# -----------------------------

dataset = load_dataset("json", data_files=DATA_PATH)

def format_example(example):
    prompt = f"""### Question:
{example['question']}

### Answer:
{example['answer']}"""
    return {"text": prompt}

dataset = dataset.map(format_example)

# -----------------------------
# Tokenizer
# -----------------------------

tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
tokenizer.pad_token = tokenizer.eos_token

def tokenize(batch):
    return tokenizer(
        batch["text"],
        truncation=True,
        padding="max_length",
        max_length=MAX_LENGTH
    )

tokenized = dataset.map(
    tokenize,
    batched=True,
    remove_columns=dataset["train"].column_names
)

# -----------------------------
# Model
# -----------------------------

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    torch_dtype=torch.float32
)

model.to(device)

# -----------------------------
# LoRA config
# -----------------------------

lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["c_attn"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, lora_config)
model.print_trainable_parameters()

# -----------------------------
# Training
# -----------------------------

training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=BATCH_SIZE,
    gradient_accumulation_steps=GRAD_ACCUM,
    learning_rate=LR,
    num_train_epochs=EPOCHS,
    logging_steps=5,
    save_strategy="epoch",
    save_total_limit=2,
    fp16=False,
    report_to="none",
    remove_unused_columns=False
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized["train"],
    data_collator=DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )
)

trainer.train()

# -----------------------------
# Save model
# -----------------------------

model.save_pretrained(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)

print(f"Training complete. Model saved to {OUTPUT_DIR}")
