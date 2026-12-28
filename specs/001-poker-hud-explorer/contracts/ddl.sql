CREATE TABLE dataset (
    dataset_id TEXT PRIMARY KEY,
    nome TEXT NOT NULL,
    origem TEXT NOT NULL,
    versao TEXT,
    licenca TEXT,
    schema_hash TEXT,
    capturado_em TIMESTAMP NOT NULL
);

CREATE TABLE split (
    split_id TEXT PRIMARY KEY,
    dataset_id TEXT NOT NULL,
    nome TEXT NOT NULL,
    FOREIGN KEY (dataset_id) REFERENCES dataset(dataset_id)
);

CREATE TABLE registro_bruto (
    registro_id TEXT PRIMARY KEY,
    dataset_id TEXT NOT NULL,
    split_id TEXT,
    indice_split INTEGER,
    payload_hash TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    estado_parsing TEXT NOT NULL,
    FOREIGN KEY (dataset_id) REFERENCES dataset(dataset_id),
    FOREIGN KEY (split_id) REFERENCES split(split_id)
);

CREATE TABLE amostra (
    amostra_id TEXT PRIMARY KEY,
    dataset_id TEXT NOT NULL,
    tamanho_solicitado INTEGER NOT NULL,
    tamanho_observado INTEGER NOT NULL,
    configuracao_json TEXT NOT NULL,
    semente INTEGER NOT NULL,
    criada_em TIMESTAMP NOT NULL,
    FOREIGN KEY (dataset_id) REFERENCES dataset(dataset_id)
);

CREATE TABLE registro_amostra (
    amostra_id TEXT NOT NULL,
    registro_id TEXT NOT NULL,
    PRIMARY KEY (amostra_id, registro_id),
    FOREIGN KEY (amostra_id) REFERENCES amostra(amostra_id),
    FOREIGN KEY (registro_id) REFERENCES registro_bruto(registro_id)
);

CREATE TABLE mao (
    mao_id TEXT PRIMARY KEY,
    registro_id TEXT NOT NULL,
    variante TEXT,
    modalidade TEXT,
    quantidade_assentos INTEGER,
    small_blind DECIMAL,
    big_blind DECIMAL,
    antes DECIMAL,
    stack_efetivo_bb DECIMAL,
    estado_validacao TEXT NOT NULL,
    FOREIGN KEY (registro_id) REFERENCES registro_bruto(registro_id)
);

CREATE TABLE jogador_na_mao (
    jogador_mao_id TEXT PRIMARY KEY,
    mao_id TEXT NOT NULL,
    assento INTEGER,
    posicao TEXT,
    ativo BOOLEAN,
    stack_inicial DECIMAL,
    stack_efetivo_bb DECIMAL,
    FOREIGN KEY (mao_id) REFERENCES mao(mao_id)
);

CREATE TABLE acao (
    acao_id TEXT PRIMARY KEY,
    mao_id TEXT NOT NULL,
    jogador_mao_id TEXT,
    ordem INTEGER NOT NULL,
    etapa TEXT NOT NULL,
    tipo TEXT,
    valor DECIMAL,
    estado_validacao TEXT NOT NULL,
    FOREIGN KEY (mao_id) REFERENCES mao(mao_id),
    FOREIGN KEY (jogador_mao_id) REFERENCES jogador_na_mao(jogador_mao_id)
);

CREATE TABLE metrica_resultado (
    metrica_id TEXT PRIMARY KEY,
    amostra_id TEXT NOT NULL,
    mao_id TEXT,
    posicao TEXT,
    nome_metrica TEXT NOT NULL,
    oportunidades INTEGER,
    denominador INTEGER,
    valor_percentual DECIMAL,
    estado TEXT NOT NULL,
    motivo_indisponibilidade TEXT,
    registros_excluidos INTEGER,
    FOREIGN KEY (amostra_id) REFERENCES amostra(amostra_id),
    FOREIGN KEY (mao_id) REFERENCES mao(mao_id)
);

CREATE TABLE diagnostico_qualidade (
    diagnostico_id TEXT PRIMARY KEY,
    amostra_id TEXT NOT NULL,
    campo TEXT,
    registros_totais INTEGER NOT NULL,
    nulos INTEGER NOT NULL,
    desconhecidos INTEGER NOT NULL,
    incompativeis INTEGER NOT NULL,
    descartados INTEGER NOT NULL,
    motivo TEXT,
    FOREIGN KEY (amostra_id) REFERENCES amostra(amostra_id)
);

CREATE TABLE proveniencia (
    proveniencia_id TEXT PRIMARY KEY,
    amostra_id TEXT NOT NULL,
    fonte TEXT NOT NULL,
    versao TEXT,
    licenca TEXT,
    filtros_json TEXT NOT NULL,
    data_acesso TIMESTAMP NOT NULL,
    configuracao_hash TEXT,
    FOREIGN KEY (amostra_id) REFERENCES amostra(amostra_id)
);
