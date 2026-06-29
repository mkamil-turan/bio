from enum import Enum

class Molecule(Enum):
    DNA = "DNA"
    RNA = "RNA"
    PROTEIN = "Protein"

class HGNC_Searchable_Fields(Enum):
    OMIM_ID ="omim_id"
    CCSD_ID = "ccds_id"
    ALIAS_SYMBOL = "alias_symbol"
    STATUS = "status"
    ALIAS_NAME_STRING = "alias_name_string"
    MGD_ID = "mgd_id"
    LOCUS_TYPE = "locus_type"
    VEGA_ID = "vega_id"
    PREV_NAME_STRING = "prev_name_string"
    RGD_ID = "rgd_id"
    ENSEMBL_GENE_ID = "ensembl_gene_id"
    UCSC_ID = "ucsc_id"
    LOCUS_GROUP = "locus_group"
    RNA_CENTRAL_ID = "rna_central_id"
    LOCATION_SORTABLE = "location_sortable"
    CURATOR_NOTES = "curator_notes"
    SYMBOL = "symbol"
    PREV_SYMBOL = "prev_symbol"
    UNIPROT_IDS = "uniprot_ids"
    ENTREZ_ID = "entrez_id"
    REFSEQ_ACCESSION = "refseq_accession"
    ENA = "ena"
    NAME = "name"
    PREV_NAME = "prev_name"
    MANE_SELECT = "mane_select"
    ALIAS_NAME = "alias_name"
    HGNC_ID = "hgnc_id"

class HGNC_Database_Fields(Enum):
    SYMBOL = 'symbol'
    UCSC_ID = 'ucsc_id'
    LOCATION = 'location'
    OMIM_ID = 'omim_id'
    LOCATION_SORTABLE = 'location_sortable'
    LOCUS_GROUP = 'locus_group'
    MEROPS = 'merops'
    GENE_GROUP_ID = 'gene_group_id'
    HGNC_ID = 'hgnc_id'
    ENTREZ_ID = 'entrez_id'
    MGD_ID = 'mgd_id'
    NAME = 'name'
    UNIPROT_IDS = 'uniprot_ids'
    DATE_MODIFIED = 'date_modified'
    MANE_SELECT = 'mane_select'
    GENE_GROUP = 'gene_group'
    STATUS = 'status'
    CCSD_ID = 'ccds_id'
    VEGA_ID = 'vega_id'
    LOCUS_TYPE = 'locus_type'
    UUID = 'uuid'
    RGD_ID = 'rgd_id'
    DATE_APPROVED_RESERVED = 'date_approved_reserved'
    PUBMED_ID = 'pubmed_id'
    AGR = 'agr'
    ENSEMBL_GENE_ID = 'ensembl_gene_id'
    REFSEQ_ACCESSION = 'refseq_accession'

class NcbiGeneFormat(Enum):
    FASTA_GENE = "fasta_gene"
    FASTA_TRANSCRIPT = "fasta_transcript"
    FASTA_PROTEIN = "fasta_protein"
    GENBANK = "genbank"
    GENE_TABLE = "gene_table"
    
class NcbiGeneOrganism(Enum):
    HUMAN = "9606"
    MOUSE = "10090"
    RAT = "10116"
    ZEBRAFISH = "7955"
    FRUIT_FLY = "7227"
    WORM = "6239"