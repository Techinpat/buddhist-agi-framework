# n8n No-Code Workflow

A drag-and-drop version of the BCA loop for users who prefer no-code orchestration.

## Setup (5 min)

1. **Import workflow**
   - Open n8n → Workflows → Import from File
   - Select `buddhist_agent_workflow.json`

2. **Add credentials**
   - Anthropic API → paste your `ANTHROPIC_API_KEY`
   - Pinecone API → paste key + environment

3. **Create Pinecone index**
   - Name: `sanna-memory`
   - Dimension: `1536`
   - Metric: `cosine`

4. **Activate workflow** → copy webhook URL

## Test

```bash
curl -X POST https://your-n8n/webhook/buddhist-agent \
  -H "Content-Type: application/json" \
  -d '{"text":"ฉันเครียดเรื่องงาน"}'
```

## Node Map

| n8n node | BCA phase |
|----------|-----------|
| Webhook | Input |
| Function: ผัสสะ | Contact (multimodal fusion) |
| Anthropic: เวทนา | Valence classification |
| Pinecone: สัญญา | Memory recall |
| Anthropic: สังขาร | Intent formation |
| IF: สติ Check | Mindful filter (harm_risk < 0.6) |
| Anthropic: วิญญาณ→กรรม | Action generation |
| Pinecone: วิบาก | Memory write |
