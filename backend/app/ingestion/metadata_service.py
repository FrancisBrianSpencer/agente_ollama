import json
from datetime import datetime

class MetadataService:
    @staticmethod
    def save(dataset_name, dataframe):
        metadata = {
            'dataset': dataset_name,
            'rows': dataframe.height,
            'columns': dataframe.columns,
            'created_at': datetime.utcnow().isoformat()
        }
        with open(f'/data/metadata/{dataset_name}.json','w',encoding='utf-8') as f:
            json.dump(metadata,f,indent=4,ensure_ascii=False)
        return metadata
